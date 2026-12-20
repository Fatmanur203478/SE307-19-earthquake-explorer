import json
import geopandas as gpd
from pathlib import Path


def load_turkey_provinces():

    file_path = (
        Path(__file__).parent
        / "data"
        / "turkey_provinces.geojson"
    )

    provinces = gpd.read_file(file_path)

    provinces = provinces.to_crs("EPSG:4326")

    return provinces


def load_turkey_provinces_geojson():
    """Load Turkish province boundaries as a GeoJSON dict for Plotly maps."""
    file_path = (
        Path(__file__).parent
        / "data"
        / "turkey_provinces.geojson"
    )

    with open(file_path, encoding="utf-8") as file:
        return json.load(file)

def match_earthquakes_to_provinces(df, provinces):

    earthquakes = gpd.GeoDataFrame(
        df.copy(),
        geometry=gpd.points_from_xy(
            df["longitude"],
            df["latitude"]
        ),
        crs="EPSG:4326"
    )

    matched = gpd.sjoin(
        earthquakes,
        provinces[["name_en", "geometry"]],
        how="left",
        predicate="within"
    )

    matched = matched.rename(
        columns={"name_en": "province"}
    )

    return matched.drop(columns=["index_right"])