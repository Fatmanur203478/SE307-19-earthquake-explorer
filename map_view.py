import plotly.express as px
import streamlit as st

def create_earthquake_map(df):
    map_df = df[
    ["latitude", "longitude", "mag", "depth", "place"]
].copy()

    if len(map_df) > 1500:
        map_df = map_df.sample(n=1500, random_state=42)

    # Keep marker sizes non-negative
    map_df["marker_size"] = map_df["mag"].clip(lower=0) + 1

    fig = px.scatter_geo(
        map_df,
        lat="latitude",
        lon="longitude",
        size="marker_size",
        size_max=5,
        color="mag",
        color_continuous_scale="Plasma",
        hover_data=["depth", "place"]
    )
    fig.update_layout(
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
        height=400,
        margin=dict(l=0, r=0, t=5, b=5),
        
        coloraxis_colorbar=dict(
            title="Magnitude",
            tickvals=[3, 5, 7],
            ticktext=["3.0", "5.0", "7.0"]
        ),
        geo=dict(
        scope="world",
        projection=dict(type="natural earth"),
        center=dict(lat=0, lon=0),
        bgcolor="#DCEAF2",
        showland=True,
        landcolor="#E5DFC9",
        showocean=True,
        oceancolor="#DCEAF2",
        showcountries=True,
        countrycolor="#A6A6A6",
        showcoastlines=True,
        coastlinecolor="#929292"
        )
    )

    return fig

def create_density_map(df):
    map_df = df[["latitude", "longitude"]].copy()

    # Group earthquakes into 2-degree geographic cells
    map_df["lat_bin"] = (map_df["latitude"] // 2) * 2 + 1
    map_df["lon_bin"] = (map_df["longitude"] // 2) * 2 + 1

    density_df = (
        map_df.groupby(["lat_bin", "lon_bin"])
        .size()
        .reset_index(name="count")
    )

    fig = px.scatter_geo(
        density_df,
        lat="lat_bin",
        lon="lon_bin",
        color="count",
        color_continuous_scale="Inferno",
        hover_data={"count": True, "lat_bin": False, "lon_bin": False}
    )

    fig.update_traces(
        marker=dict(
            size=7,
            opacity=0.85,
            line=dict(width=0.4, color="#F2E8D5")
        )
    )

    fig.update_layout(
    paper_bgcolor="#0E1117",
    plot_bgcolor="#0E1117",
    height=400,
    margin=dict(l=0, r=0, t=5, b=5),
    coloraxis_colorbar=dict(
        title="Earthquake Count"
    ),
    geo=dict(
        scope="world",
        projection=dict(type="natural earth"),
        center=dict(lat=0, lon=0),
        showland=True,
        landcolor="#E5DFC9",
        showocean=True,
        oceancolor="#DCEAF2",
        showcountries=True,
        countrycolor="#A6A6A6",
        showcoastlines=True,
        coastlinecolor="#929292"
        )
    )
    
    return fig

def create_depth_map(df):
    map_df = df[
    ["latitude", "longitude", "depth", "mag", "place"]
].copy()

    if len(map_df) > 1500:
        map_df = map_df.sample(n=1500, random_state=42)

    fig = px.scatter_geo(
        map_df,
        lat="latitude",
        lon="longitude",
        color="depth",
        color_continuous_scale="Viridis",
        hover_data=["mag", "place", "depth"]
    )

    fig.update_traces(
        marker=dict(
            size=7,
            opacity=0.85,
            line=dict(width=0.4, color="#F2E8D5")
        )
    )

    fig.update_layout(
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
        height=400,
        margin=dict(l=0, r=0, t=5, b=5),
        coloraxis_colorbar=dict(

            title="Depth (km)"
        ),
            
        geo=dict(
            scope="world",
            projection=dict(type="natural earth"),
            center=dict(lat=0, lon=0),
            bgcolor="#DCEAF2",
            showland=True,
            landcolor="#E5DFC9",
            showocean=True,
            oceancolor="#DCEAF2",
            showcountries=True,
            countrycolor="#A6A6A6",
            showcoastlines=True,
            coastlinecolor="#929292"
        )
    )

    return fig
