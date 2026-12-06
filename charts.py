import plotly.express as px


def create_magnitude_chart(df):

    fig = px.histogram(
        df,
        x="mag",
        nbins=30,
        color_discrete_sequence=["#4C9BE8"],
        labels={"mag": "Magnitude", "count": "Number of Earthquakes"}
    )

    fig.update_layout(
        xaxis_title="Magnitude",
        yaxis_title="Number of Earthquakes",
        bargap=0.1,
        font=dict(
            color="#E6EAF0",
            size=14
        ),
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
        line=dict(color="#A78BFA", width=2),
        marker=dict(color="#A78BFA", size=6)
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

    fig.update_layout(
        font=dict(
            color="#E6EAF0",
            size=14
        ),
    )

    return fig