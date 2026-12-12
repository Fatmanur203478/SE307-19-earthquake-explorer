import json
import plotly.graph_objects as go
import streamlit as st

@st.cache_data
def load_fault_lines():
    with open("data/active_faults.geojson", encoding="utf-8") as file:
        fault_data = json.load(file)

    return fault_data

@st.cache_data
def get_fault_coordinates():

    fault_data = load_fault_lines()

    longitudes = []
    latitudes = []

    for feature in fault_data["features"]:
        coordinates = feature["geometry"]["coordinates"]

        for coordinate in coordinates:
            longitudes.append(coordinate[0])
            latitudes.append(coordinate[1])

        longitudes.append(None)
        latitudes.append(None)

    return longitudes, latitudes


def add_fault_lines(fig):

    longitudes, latitudes = get_fault_coordinates()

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