import pandas as pd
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

def create_timeline_map(df, max_points=1500):
    """Animated map view: earthquake locations build up over time.

    Events are grouped into time frames (months, or years when the
    selected date range is long) and shown cumulatively, so each
    animation frame adds the earthquakes of that period to the map.
    """

    map_df = df[
        ["time", "latitude", "longitude", "mag", "depth", "place"]
    ].copy()

    map_df = map_df.dropna(subset=["time", "latitude", "longitude"])

    # Order events from the oldest to the newest
    map_df = map_df.sort_values("time")

    # Keep the animation responsive, like the other map modes
    if len(map_df) > max_points:
        map_df = map_df.sample(n=max_points, random_state=42)
        map_df = map_df.sort_values("time")

    # Use months as frames; switch to years for long date ranges
    month_labels = map_df["time"].dt.strftime("%Y-%m")

    if month_labels.nunique() > 36:
        map_df["time_frame"] = map_df["time"].dt.strftime("%Y")
    else:
        map_df["time_frame"] = month_labels

    frames_in_order = sorted(map_df["time_frame"].unique())

    # Each frame keeps every event up to that point (cumulative view)
    frame_data = [
        map_df[map_df["time_frame"] <= period].assign(animation_frame=period)
        for period in frames_in_order
    ]

    if frame_data:
        timeline_df = pd.concat(frame_data, ignore_index=True)
    else:
        timeline_df = map_df.head(0).assign(
            animation_frame=[], marker_size=[]
        )

    # Keep marker sizes non-negative
    timeline_df["marker_size"] = timeline_df["mag"].clip(lower=0) + 1

    fig = px.scatter_geo(
        timeline_df,
        lat="latitude",
        lon="longitude",
        size="marker_size",
        size_max=5,
        color="mag",
        color_continuous_scale="Plasma",
        hover_data=["depth", "place"],
        animation_frame="animation_frame",
        category_orders={"animation_frame": frames_in_order}
    )

    # Make the animation play a bit faster than the default speed,
    # but only when the plotly version provides the expected controls
    try:
        fig.layout.updatemenus[0].buttons[0].args[2]["frame"]["duration"] = 300
    except (IndexError, KeyError, TypeError):
        pass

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


def _ring_signed_area(ring):
    """Return signed planar area (positive = counter-clockwise, negative = clockwise)."""
    area = 0.0
    for i in range(len(ring) - 1):
        x1, y1 = ring[i][0], ring[i][1]
        x2, y2 = ring[i + 1][0], ring[i + 1][1]
        area += (x1 * y2) - (x2 * y1)
    return area / 2.0


def _orient_polygon_for_plotly(rings):
    """Plotly D3-geo expects clockwise exterior rings and counter-clockwise holes."""
    oriented = []
    for idx, ring in enumerate(rings):
        area = _ring_signed_area(ring)
        if idx == 0 and area > 0:
            oriented.append(list(reversed(ring)))
        elif idx > 0 and area < 0:
            oriented.append(list(reversed(ring)))
        else:
            oriented.append(ring)
    return oriented


def _orient_geojson_for_plotly(provinces_geojson):
    """Return a copy of the GeoJSON with D3-geo compatible winding order."""
    oriented_features = []
    for feature in provinces_geojson.get("features", []):
        geom = feature.get("geometry") or {}
        gtype = geom.get("type")
        coords = geom.get("coordinates", [])
        if gtype == "Polygon":
            new_coords = _orient_polygon_for_plotly(coords)
        elif gtype == "MultiPolygon":
            new_coords = [_orient_polygon_for_plotly(poly) for poly in coords]
        else:
            new_coords = coords
        oriented_features.append(
            {
                **feature,
                "geometry": {**geom, "coordinates": new_coords},
            }
        )
    return {**provinces_geojson, "features": oriented_features}


def create_turkey_province_choropleth(province_summary_df, provinces_geojson):
    """Create a choropleth map of Turkish provinces shaded by earthquake count."""
    oriented_geojson = _orient_geojson_for_plotly(provinces_geojson)

    all_provinces = sorted(
        {
            feature["properties"]["name_en"]
            for feature in oriented_geojson.get("features", [])
            if feature.get("properties", {}).get("name_en")
        }
    )

    base_df = pd.DataFrame({"province": all_provinces})
    merged_df = base_df.merge(province_summary_df, on="province", how="left")
    merged_df["total_earthquakes"] = (
        merged_df["total_earthquakes"].fillna(0).astype(int)
    )

    fig = px.choropleth(
        merged_df,
        geojson=oriented_geojson,
        locations="province",
        featureidkey="properties.name_en",
        color="total_earthquakes",
        color_continuous_scale="YlOrRd",
        hover_name="province",
        hover_data={
            "province": False,
            "total_earthquakes": ":,",
            "average_magnitude": ":.2f",
            "max_magnitude": ":.1f",
            "average_depth": ":.1f",
        },
        labels={
            "total_earthquakes": "Earthquakes",
            "average_magnitude": "Avg Magnitude",
            "max_magnitude": "Max Magnitude",
            "average_depth": "Avg Depth (km)",
        },
    )

    fig.update_geos(
        projection_type="mercator",
        lataxis_range=[35.5, 42.6],
        lonaxis_range=[25.5, 45.2],
        visible=False,
        bgcolor="#0E1117",
    )

    fig.update_traces(
        marker_line_color="#2A3142",
        marker_line_width=0.7,
    )

    fig.update_layout(
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
        height=380,
        margin=dict(l=0, r=0, t=10, b=0),
        coloraxis_colorbar=dict(title="Earthquakes"),
        font=dict(color="#E6EAF0", size=13),
    )

    return fig

