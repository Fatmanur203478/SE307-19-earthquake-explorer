import pandas as pd
import requests
from pathlib import Path
import os
import shutil
from datetime import datetime


EARTHQUAKE_COLUMNS = [
    "time",
    "latitude",
    "longitude",
    "depth",
    "mag",
    "magType",
    "nst",
    "gap",
    "dmin",
    "rms",
    "net",
    "id",
    "updated",
    "place",
    "type",
    "horizontalError",
    "depthError",
    "magError",
    "magNst",
    "status",
    "locationSource",
    "magSource",
]

REQUIRED_UPLOAD_COLUMNS = {"time", "latitude", "longitude", "mag"}


def load_earthquake_data():

    # Find the CSV file inside the data folder
    file_path = Path(__file__).parent / "data" / "earthquakes.csv"

    # Read the CSV file
    df = pd.read_csv(file_path)

    # Convert the time column into datetime format
    df["time"] = pd.to_datetime(df["time"], utc=True)

    # Remove rows with missing important information
    df = df.dropna(subset=["time", "latitude", "longitude", "mag"])

    return df


def fetch_earthquake_data(start_time):
    url = "https://earthquake.usgs.gov/fdsnws/event/1/query"

    start_time = pd.to_datetime(start_time, utc=True)
    start_time = start_time.strftime("%Y-%m-%dT%H:%M:%S")

    params = {
        "format": "geojson",
        "starttime": start_time,
        "limit": 20000,
        "orderby": "time-asc"
    }

    response = requests.get(
        url,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    try:
        data = response.json()
    except ValueError as error:
        raise ValueError(
            "USGS API returned an invalid JSON response."
        ) from error

    if not isinstance(data, dict):
        raise ValueError("Unexpected USGS API response format.")

    if not isinstance(data.get("features"), list):
        raise ValueError(
            "USGS API response does not contain a valid features list."
        )

    return data


def convert_geojson_to_dataframe(data):

    # Get earthquake features from GeoJSON
    features = data["features"]

    # Store converted earthquake records
    earthquakes = []

    for feature in features:

        properties = feature.get("properties") or {}
        geometry = feature.get("geometry") or {}

        coordinates = geometry.get("coordinates")

        if not isinstance(coordinates, list) or len(coordinates) < 3:
            continue

        earthquake = {
            "time": properties.get("time"),
            "latitude": coordinates[1],
            "longitude": coordinates[0],
            "depth": coordinates[2],
            "mag": properties.get("mag"),
            "magType": properties.get("magType"),
            "nst": properties.get("nst"),
            "gap": properties.get("gap"),
            "dmin": properties.get("dmin"),
            "rms": properties.get("rms"),
            "net": properties.get("net"),
            "id": feature.get("id"),
            "updated": properties.get("updated"),
            "place": properties.get("place"),
            "type": properties.get("type"),
            "horizontalError": properties.get("horizontalError"),
            "depthError": properties.get("depthError"),
            "magError": properties.get("magError"),
            "magNst": properties.get("magNst"),
            "status": properties.get("status"),
            "locationSource": properties.get("locationSource"),
            "magSource": properties.get("magSource")
        }

        if properties.get("time") is None:
            continue

        earthquakes.append(earthquake)

    # Convert records into a DataFrame (preserve schema when no valid features exist)
    if not earthquakes:
        df = pd.DataFrame(columns=EARTHQUAKE_COLUMNS)
        df["time"] = pd.to_datetime(df["time"], utc=True)
        df["updated"] = pd.to_datetime(df["updated"], utc=True)
        return df

    df = pd.DataFrame(earthquakes)

    # Convert time columns into datetime format
    df["time"] = pd.to_datetime(df["time"], unit="ms", utc=True)
    df["updated"] = pd.to_datetime(df["updated"], unit="ms", utc=True)

    return df


def merge_earthquake_data(existing_df, new_df):

    # Create copies to protect original DataFrames
    existing_df = existing_df.copy()
    new_df = new_df.copy()

    # Ensure datetime columns have consistent formats
    for df in [existing_df, new_df]:
        df["time"] = pd.to_datetime(df["time"], utc=True)
        df["updated"] = pd.to_datetime(
            df["updated"],
            utc=True,
            errors="coerce"
        )

    # Combine existing and new earthquake records
    combined_df = pd.concat(
        [existing_df, new_df],
        ignore_index=True
    )

    # Remove duplicate earthquakes using their IDs
    combined_df = combined_df.drop_duplicates(
        subset=["id"],
        keep="last"
    )

    # Sort records by earthquake time
    combined_df = combined_df.sort_values(
        by="time"
    ).reset_index(drop=True)

    return combined_df

def save_earthquake_data(df):

    # Define the main CSV file path
    file_path = Path(__file__).parent / "data" / "earthquakes.csv"

    # Create a timestamp for the backup filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = file_path.with_name(
        f"earthquakes_backup_{timestamp}.csv"
    )

    # Define a temporary file path
    temp_path = file_path.with_name("earthquakes_temp.csv")

    if df.empty:
        raise ValueError("Cannot save an empty earthquake dataset.")

    try:
        # Save the new data to a temporary file
        df.to_csv(temp_path, index=False)

        # Create a backup of the existing archive
        shutil.copy2(file_path, backup_path)

        # Replace the old archive with the new data
        os.replace(temp_path, file_path)

        print("Earthquake data successfully saved.")
        print("Backup file:", backup_path)

    except Exception:
        # Remove the temporary file if an error occurs
        if temp_path.exists():
            temp_path.unlink()

        raise

def update_earthquake_archive():

    # Load the existing earthquake archive
    existing_df = load_earthquake_data()

    # Find the latest earthquake date in the archive
    last_time = existing_df["time"].max()

    # Go back one day to capture possible updates
    start_time = last_time - pd.Timedelta(days=1)

    # Fetch new earthquake data from USGS
    raw_data = fetch_earthquake_data(start_time)

    if len(raw_data["features"]) >= 20000:
        raise ValueError(
            "USGS API result reached the 20,000 record limit. "
            "Archive update stopped to prevent incomplete data."
        )

    # Stop if no new data is available
    if not raw_data.get("features"):
        print("No new earthquake records found.")
        return existing_df

    # Convert API response into a DataFrame
    new_df = convert_geojson_to_dataframe(raw_data)

    # Remove records with missing essential information
    new_df = new_df.dropna(
        subset=["time", "latitude", "longitude", "mag", "id"]
    )

    # Merge old and new earthquake records
    merged_df = merge_earthquake_data(existing_df, new_df)

    # Check for missing or duplicate IDs
    if merged_df["id"].isna().any():
        raise ValueError("Missing earthquake IDs found!")

    if merged_df["id"].duplicated().any():
        raise ValueError("Duplicate earthquake IDs found!")

    # Save the updated archive safely
    save_earthquake_data(merged_df)

    print("Previous records:", len(existing_df))
    print("API records:", len(new_df))
    print("Updated archive:", len(merged_df))

    return merged_df


def load_uploaded_earthquake_csv(uploaded_file):
    """Load and validate a user-uploaded USGS-style earthquake CSV file.

    Returns a tuple of ``(validated_df, warnings_list)``.
    """
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as error:
        raise ValueError(f"Could not read CSV file: {error}") from error

    missing_required = sorted(REQUIRED_UPLOAD_COLUMNS - set(df.columns))
    if missing_required:
        raise ValueError(
            "Uploaded CSV is missing required column(s): "
            + ", ".join(missing_required)
        )

    warnings = []
    df = df.copy()
    initial_count = len(df)

    df["time"] = pd.to_datetime(df["time"], utc=True, errors="coerce")
    for numeric_col in ["latitude", "longitude", "mag"]:
        df[numeric_col] = pd.to_numeric(df[numeric_col], errors="coerce")

    if "depth" in df.columns:
        df["depth"] = pd.to_numeric(df["depth"], errors="coerce")
    else:
        df["depth"] = float("nan")
        warnings.append(
            "Column 'depth' was not found; depth values were set to missing."
        )

    if "place" not in df.columns:
        df["place"] = "Unknown location"
        warnings.append(
            "Column 'place' was not found; locations were labeled 'Unknown location'."
        )

    df = df.dropna(subset=["time", "latitude", "longitude", "mag"]).reset_index(
        drop=True
    )

    dropped_count = initial_count - len(df)
    if dropped_count > 0:
        warnings.append(
            f"Skipped {dropped_count:,} row(s) with invalid or missing "
            "time, coordinates, or magnitude."
        )

    if df.empty:
        raise ValueError(
            "The uploaded CSV contains no valid earthquake records after validation."
        )

    if "id" not in df.columns:
        df["id"] = [f"uploaded_{idx}" for idx in range(len(df))]
        warnings.append(
            "Column 'id' was not found; generated synthetic event IDs."
        )
    else:
        missing_ids = df["id"].isna() | (df["id"].astype(str).str.strip() == "")
        if missing_ids.any():
            df.loc[missing_ids, "id"] = [
                f"uploaded_{idx}" for idx in df.index[missing_ids]
            ]
            warnings.append(
                f"Generated synthetic IDs for {int(missing_ids.sum()):,} record(s) "
                "with missing IDs."
            )

    return df, warnings


def get_dataset_quality_report(df, data_dir=None):
    """Compute a summary of dataset completeness, integrity, and local backups."""
    if data_dir is None:
        data_dir = Path(__file__).parent / "data"
    else:
        data_dir = Path(data_dir)

    total_records = int(len(df))
    date_min = None
    date_max = None
    if total_records > 0 and "time" in df.columns:
        valid_times = pd.to_datetime(df["time"], utc=True, errors="coerce").dropna()
        if not valid_times.empty:
            date_min = valid_times.min()
            date_max = valid_times.max()

    if "id" in df.columns and total_records > 0:
        unique_ids = int(df["id"].dropna().nunique())
        duplicate_ids = int(df["id"].dropna().duplicated().sum())
    else:
        unique_ids = 0
        duplicate_ids = 0

    unique_countries = (
        int(df["country"].dropna().nunique())
        if "country" in df.columns
        else 0
    )
    unclassified_countries = (
        int(df["country"].isna().sum())
        if "country" in df.columns
        else 0
    )
    matched_provinces = (
        int(df["province"].dropna().nunique())
        if "province" in df.columns
        else 0
    )

    columns_to_check = [
        "depth",
        "place",
        "magType",
        "nst",
        "magError",
        "depthError",
        "horizontalError",
        "status",
        "country",
        "region",
    ]
    missing_summary = []
    for col in columns_to_check:
        if col in df.columns:
            missing_count = int(df[col].isna().sum())
            missing_pct = (
                round((missing_count / total_records) * 100, 2)
                if total_records > 0
                else 0.0
            )
            missing_summary.append(
                {
                    "Column": col,
                    "Missing Count": missing_count,
                    "Missing (%)": missing_pct,
                }
            )

    archive_path = data_dir / "earthquakes.csv"
    archive_size_mb = (
        round(archive_path.stat().st_size / (1024 * 1024), 2)
        if archive_path.exists()
        else None
    )

    backup_files = (
        sorted(
            [p.name for p in data_dir.glob("earthquakes_backup_*.csv")],
            reverse=True,
        )
        if data_dir.exists()
        else []
    )

    return {
        "total_records": total_records,
        "date_min": date_min,
        "date_max": date_max,
        "unique_ids": unique_ids,
        "duplicate_ids": duplicate_ids,
        "unique_countries": unique_countries,
        "unclassified_countries": unclassified_countries,
        "matched_provinces": matched_provinces,
        "missing_summary": missing_summary,
        "archive_size_mb": archive_size_mb,
        "backup_files": backup_files,
    }