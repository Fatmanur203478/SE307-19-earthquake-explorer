import plotly.express as px

def create_magnitude_chart(df):

    fig = px.histogram(
        df,
        x="mag",
        nbins=30,
        color_discrete_sequence=["#4C9BE8"],
        labels={
            "mag": "Magnitude",
            "count": "Number of Earthquakes"
        }
    )

    if not df.empty:
        min_mag = float(df["mag"].min())
        max_mag = float(df["mag"].max())

        fig.update_traces(
            xbins=dict(
                start=min_mag - 0.1,
                end=max_mag + 0.1,
                size=0.2
            )
        )

        fig.update_xaxes(
            range=[min_mag - 0.2, max_mag + 0.2],
            dtick=0.5
        )

    fig.update_layout(
        xaxis_title="Magnitude",
        yaxis_title="Number of Earthquakes",
        bargap=0.1,
        font=dict(
            color="#E6EAF0",
            size=14
        )
    )

    return fig

def create_depth_chart(df):

    fig = px.histogram(
        df,
        x="depth",
        nbins=30,
        color_discrete_sequence=["#20BFA9"],
        labels={
            "depth": "Depth (km)",
            "count": "Number of Earthquakes"
        }
    )
     
    if not df.empty:
        min_depth = float(df["depth"].min())
        max_depth = float(df["depth"].max())

        fig.update_traces(
            xbins=dict(
                start=min_depth,
                end=max_depth + 25,
                size=25
            )
        )

        fig.update_xaxes(
            range=[min(0, min_depth), max_depth + 25],
            dtick=100
        )

    fig.update_layout(
        xaxis_title="Depth (km)",
        yaxis_title="Number of Earthquakes",
        bargap=0.1,
        font=dict(
            color="#E6EAF0",
            size=14
        ),
    )

    return fig
    
def create_magnitude_depth_chart(df):

    fig = px.scatter(
        df,
        x="depth",
        y="mag",
        color="mag",
        color_continuous_scale="Plasma",
        labels={
            "depth": "Depth (km)",
            "mag": "Magnitude"
        }
    )
    
    fig.update_traces(
        marker=dict(
            size=4,
            opacity=0.55
        ),
        hovertemplate=(
            "<b>Earthquake Details</b><br>"
            "Depth: %{x:.1f} km<br>"
            "Magnitude: %{y:.2f}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        xaxis_title="Depth (km)",
        yaxis_title="Magnitude",
        font=dict(
            color="#E6EAF0",
            size=14
        ),
        coloraxis_colorbar=dict(
            title="Magnitude",
            tickvals=[3, 5, 7],
            ticktext=[
                "3 - Low",
                "5 - Moderate",
                "7 - High"
            ]
        )
    )

    return fig

def create_daily_earthquake_chart(df):

    daily_counts = df.resample("D", on="time").size()

    fig = px.line(
        daily_counts,
        x=daily_counts.index,
        y=daily_counts.values,
        markers=True,
        labels={
            "x": "Date",
            "y": "Number of Earthquakes"
        }
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Number of Earthquakes",
        font=dict(
            color="#E6EAF0",
            size=14
        ),
    )

    fig.update_traces(
        line=dict(
            color="#A78BFA",
            width=2
        ),
        marker=dict(
            color="#A78BFA",
            size=3
        ),
        hovertemplate=(
            "<b>Daily Earthquake Activity</b><br>"
            "Date: %{x|%d %B %Y}<br>"
            "Earthquakes: %{y}"
            "<extra></extra>"
        )
    )


    return fig

def create_monthly_earthquake_chart(df):
    monthly_counts = df.resample("ME", on="time").size()

    fig = px.bar(
        x=monthly_counts.index,
        y=monthly_counts.values,
        text=monthly_counts.values,
        color_discrete_sequence=["#F4B942"],
        labels={
            "x": "Month",
            "y": "Number of Earthquakes"
        }
    )
    
    fig.update_traces(
        textposition="outside",
        textangle=0,
        textfont=dict(size=11),
        cliponaxis=False,
        hovertemplate=(
            "<b>Monthly Earthquake Activity</b><br>"
            "Month: %{x|%B %Y}<br>"
            "Earthquakes: %{y}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        font=dict(
            color="#E6EAF0",
            size=14
        ),
    )

    return fig

def create_magnitude_category_chart(df):
    from earthquake_stats import get_magnitude_category_counts

    counts = get_magnitude_category_counts(df)

    fig = px.bar(
        x=list(counts.keys()),
        y=list(counts.values()),
        labels={
            "x": "Magnitude Range",
            "y": "Number of Earthquakes"
        },
        color_discrete_sequence=["#C76F9C"]
    )

    fig.update_traces(
        texttemplate="%{y:,}",
        textposition="outside",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Earthquakes: %{y:,}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        height=350,
        showlegend=False,
        margin=dict(l=10, r=10, t=35, b=10)
    )

    return fig


def create_depth_category_chart(df):
    """Create a bar chart breaking down Shallow, Intermediate, and Deep earthquakes."""
    from earthquake_stats import get_depth_category_counts

    counts = get_depth_category_counts(df)
    # Hide the unclassified bar when there are no negative or missing depths
    if counts.get("Unclassified (<0 / N/A)", 0) == 0:
        counts = {
            k: v for k, v in counts.items() if k != "Unclassified (<0 / N/A)"
        }

    labels = list(counts.keys())
    values = list(counts.values())

    color_map = {
        "Shallow (<70 km)": "#20BFA9",
        "Intermediate (70–300 km)": "#4C9BE8",
        "Deep (300+ km)": "#A78BFA",
        "Unclassified (<0 / N/A)": "#8C95A6",
    }

    fig = px.bar(
        x=labels,
        y=values,
        color=labels,
        color_discrete_map=color_map,
        labels={
            "x": "Depth Category",
            "y": "Number of Earthquakes",
        },
    )

    fig.update_traces(
        texttemplate="%{y:,}",
        textposition="outside",
        cliponaxis=False,
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Earthquakes: %{y:,}"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        height=350,
        showlegend=False,
        margin=dict(l=10, r=10, t=35, b=10),
        font=dict(color="#E6EAF0", size=14),
    )

    return fig


def create_turkey_province_chart(province_summary_df, top_n=10):
    """Create a horizontal bar chart of the most active Turkish provinces."""
    top_df = province_summary_df.head(top_n).sort_values(
        by="total_earthquakes", ascending=True
    )

    fig = px.bar(
        top_df,
        x="total_earthquakes",
        y="province",
        orientation="h",
        color="total_earthquakes",
        color_continuous_scale="Tealgrn",
        custom_data=["max_magnitude", "average_magnitude", "average_depth"],
        labels={
            "total_earthquakes": "Number of Earthquakes",
            "province": "Province",
        },
    )

    fig.update_traces(
        texttemplate="%{x:,}",
        textposition="outside",
        cliponaxis=False,
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Earthquakes: %{x:,}<br>"
            "Max Magnitude: %{customdata[0]:.1f}<br>"
            "Avg Magnitude: %{customdata[1]:.2f}<br>"
            "Avg Depth: %{customdata[2]:.1f} km"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        height=380,
        coloraxis_showscale=False,
        margin=dict(l=10, r=30, t=20, b=10),
        font=dict(color="#E6EAF0", size=13),
    )

    return fig
