
import json
import plotly.graph_objects as go


def load_fault_lines():
    with open("data/active_faults.geojson", encoding="utf-8") as file:
        fault_data = json.load(file)

    return fault_data

def add_fault_lines(fig, fault_data):
    longitudes = []
    latitudes = []

    for feature in fault_data["features"]:
        coordinates = feature["geometry"]["coordinates"]

        for coordinate in coordinates:
            longitude = coordinate[0]
            latitude = coordinate[1]

            longitudes.append(longitude)
            latitudes.append(latitude)

        longitudes.append(None)
        latitudes.append(None)

    fault_trace = go.Scattergeo(
        lon=longitudes,
        lat=latitudes,
        mode="lines",
        line=dict(
            color="#E05A5A",
            width=0.8
        ),
        name="Active Fault Lines",
        hoverinfo="skip"
    )

    fig.add_trace(fault_trace)

    return fig
