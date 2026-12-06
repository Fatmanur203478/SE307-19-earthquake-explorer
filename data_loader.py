import pandas as pd
from pathlib import Path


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
