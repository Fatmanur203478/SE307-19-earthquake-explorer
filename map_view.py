
import plotly.express as px

def create_earthquake_map(df):
    map_df = df.copy()

    if len(map_df) > 1500:
        map_df = map_df.sample(n=1500, random_state=42)

    # Keep marker sizes non-negative
    map_df["marker_size"] = map_df["mag"].clip(lower=0) + 1

    fig = px.scatter_geo(
        map_df,
        lat="latitude",
        lon="longitude",
        size="marker_size",
        color="mag",
        color_continuous_scale="Plasma",
        hover_data=["depth", "place"]
    )

    fig.update_layout(
        paper_bgcolor="#0E1117",
        plot_bgcolor="#0E1117",
        height=650,
        coloraxis_colorbar=dict(
            title="Magnitude",
            tickvals=[3, 5, 7],
            ticktext=["3.0", "5.0", "7.0"]
        ),
        geo=dict(
            bgcolor="#0E1117",
            showland=True,
            landcolor="#262730",
            showocean=True,
            oceancolor="#0E1117",
            showcountries=True,
            countrycolor="#555B66",
            showcoastlines=True,
            coastlinecolor="#555B66"
        )
    )

    return fig
