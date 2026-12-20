import pandas as pd

def filter_by_magnitude(df, min_magnitude):
    filtered_df = df[df["mag"] >= min_magnitude]

    return filtered_df

def filter_by_magnitude_range(df, min_magnitude, max_magnitude):
    filtered_df = df[
        (df["mag"] >= min_magnitude) &
        (df["mag"] <= max_magnitude)
    ]

    return filtered_df

def filter_by_depth(df, min_depth, max_depth):
    filtered_df = df[
        (df["depth"] >= min_depth) &
        (df["depth"] <= max_depth)
    ]

    return filtered_df

def filter_by_date(df, start_date, end_date):
    start = pd.to_datetime(start_date, utc=True)

    # Include the entire end date, not just midnight
    end = pd.to_datetime(end_date, utc=True) + pd.Timedelta(days=1)

    filtered_df = df[
        (df["time"] >= start) &
        (df["time"] < end)
    ]

    return filtered_df


def filter_by_country(df, country):
    if country is None or country == "All":
        return df

    return df[df["country"] == country]


def filter_by_region(df, region):
    if region is None or region == "All":
        return df

    return df[df["region"] == region]


def filter_by_province(df, province):
    if province is None or province == "All" or "province" not in df.columns:
        return df

    return df[df["province"] == province]


def filter_by_keyword(df, keyword):
    """Filter records by a case-insensitive literal substring across location text."""
    if keyword is None or not str(keyword).strip():
        return df

    term = str(keyword).strip()
    search_columns = [
        col for col in ["place", "country", "region", "province"] if col in df.columns
    ]
    if not search_columns:
        return df

    mask = pd.Series(False, index=df.index)
    for col in search_columns:
        mask = mask | df[col].fillna("").astype(str).str.contains(
            term, case=False, regex=False
        )

    return df[mask]
