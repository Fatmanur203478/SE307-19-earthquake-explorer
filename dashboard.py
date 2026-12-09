import streamlit as st
from data_loader import load_earthquake_data, update_earthquake_archive
from charts import (
    create_magnitude_chart,
    create_depth_chart,
    create_magnitude_depth_chart,
    create_daily_earthquake_chart,
    create_monthly_earthquake_chart
)
from map_view import create_earthquake_map, create_density_map, create_depth_map
from filters import (
    filter_by_magnitude_range,
    filter_by_depth,
    filter_by_date,
    filter_by_country,
    filter_by_region
)
from location_parser import add_location_columns
from fault_lines import load_fault_lines, add_fault_lines
from export import export_to_csv
from earthquake_stats import (

    get_total_earthquakes,
    get_average_magnitude,
    get_max_magnitude,
    get_average_depth,
    get_median_depth,
    get_magnitude_5_plus_count,
    get_magnitude_6_plus_count,
    get_magnitude_7_plus_count,
    get_top_10_largest_earthquakes
)

st.set_page_config(
    page_title="Earthquake Catalogue Explorer",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load earthquake data
@st.cache_data
def get_data():
    return load_earthquake_data()

@st.cache_data
def get_fault_data():
    return load_fault_lines()

df = get_data()
df = add_location_columns(df)

if st.session_state.pop("refresh_success", False):
    st.success("Earthquake data successfully refreshed!")

st.markdown(
    """
    <style>
    [data-testid="stSidebarCollapsedControl"]::after,
    [data-testid="collapsedControl"]::after {
        content: " Filters";
        font-size: 14px;
        font-weight: 600;
        margin-left: 6px;
        color: #E6EAF0;
        white-space: nowrap;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# Top Navigation
filters_col, menu_col, refresh_col = st.columns([1, 1, 1])

with filters_col:
    with st.popover("⚙ Filters", use_container_width=True):

        st.markdown("#### 🌍 Filters")


        # Country Filter
        countries = sorted(df["country"].dropna().unique().tolist())

        selected_country = st.selectbox(
           "Country",
           options=["All"] + countries,
           key="filter_country"
       )

        # Region Filter
        if selected_country == "All":
           regions = sorted(df["region"].dropna().unique().tolist())
        else:
            regions = sorted(
               df.loc[
                   df["country"] == selected_country,
                   "region"
               ].dropna().unique().tolist()
           )

        selected_region = st.selectbox(
           "Region",
           options=["All"] + regions,
           key="filter_region"
       )


        # Magnitude Filter
        min_mag = st.slider(
            "Minimum Magnitude",
            min_value=-1.5,
            max_value=10.0,
            value=2.5,
            step=0.1,
            key="filter_min_mag"
        )

        # Depth Filter
        min_depth, max_depth = st.slider(
            "Depth Range (km)",
            min_value=-5.0,
            max_value=700.0,
            value=(-5.0, 700.0),
            step=1.0,
            key="filter_depth"
        )

        # Date Filter
        min_date = df["time"].min().date()
        max_date = df["time"].max().date()

        selected_dates = st.date_input(
            "Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
            key="filter_date"
        )

        if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
            start_date, end_date = selected_dates
        else:
            start_date, end_date = min_date, max_date


with menu_col:
    with st.popover("☰ Menu", use_container_width=True):

        st.markdown("### Navigation")

        st.markdown("[Global Earthquake Map](#global-earthquake-map)")
        st.markdown("[Top 10 Largest Earthquakes](#top-10-largest-earthquakes)")
        st.markdown("[Latest Earthquakes](#latest-earthquakes)")
        st.markdown("[Download Filtered Data](#download-filtered-data)")

with refresh_col:

    if st.button("🔄 Refresh Data", use_container_width=True):

        try:
            with st.spinner("Updating earthquake data from USGS..."):

                update_earthquake_archive()

                # Clear cached data
                get_data.clear()

                # Store success message
                st.session_state["refresh_success"] = True

                # Reload the dashboard
                st.rerun()

        except Exception as error:
            st.error(f"Data update failed: {error}")

import base64

with open("background/earth.jpg", "rb") as image_file:
    image_base64 = base64.b64encode(image_file.read()).decode()


st.markdown(
    f"""
    <div style="background: linear-gradient(to bottom, rgba(14,17,23,0.05), rgba(14,17,23,0.15) 45%, #0E1117 100%), linear-gradient(to right, rgba(14,17,23,0.45), rgba(14,17,23,0.05)), url('data:image/jpeg;base64,{image_base64}'); background-size: cover; background-position: center 45%; min-height: 320px; padding: 65px 40px 75px 40px; display: flex; flex-direction: column; justify-content: center; margin-bottom: 20px;">
        <h1 style="color: white; font-size: 38px; margin-bottom: 12px;">
            🌍 Earthquake Catalogue Explorer
        </h1>
        <p style="color: #E0E0E0; font-size: 17px; margin-bottom: 12px;">
            Explore global earthquake activity through interactive maps,
            statistical insights and historical data.
        </p>
        <p style="color: #BFC5D2; font-size: 13px;">
            Data Source: USGS Earthquake Catalog
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# Apply all filters

filtered_df = filter_by_country(df, selected_country)

filtered_df = filter_by_region(
    filtered_df,
    selected_region
)

filtered_df = filter_by_magnitude_range(filtered_df, min_mag, 10.0)

filtered_df = filter_by_depth(
    filtered_df,
    min_depth,
    max_depth
)

filtered_df = filter_by_date(
    filtered_df,
    start_date,
    end_date
)


if filtered_df.empty:
    st.warning(
        "No earthquakes found. Please adjust your filters."
    )

else:
    st.subheader("Earthquake Data")

    col1, col2, col3, col4, col5 = st.columns(5)


    with col1:
        st.metric(
            label="🌍 Total Earthquakes",
            value=f"{get_total_earthquakes(filtered_df):,}",
            border=True
        )

    with col2:
        st.metric(
            label="📊 Records Selected (%)",
            value=f"{len(filtered_df) / len(df) * 100:.1f}%",
            border=True
        )

    with col3:
        st.metric(
            label="📈 Average Magnitude",
            value=f"{get_average_magnitude(filtered_df):.2f}",
            border=True
        )

    with col4:
        st.metric(
            label="💥 Maximum Magnitude",
            value=f"{get_max_magnitude(filtered_df):.1f}",
            border=True,
            help=(
                f"Magnitude ≥ 5.0: {get_magnitude_5_plus_count(filtered_df):,}\n\n"
                f"Magnitude ≥ 6.0: {get_magnitude_6_plus_count(filtered_df):,}\n\n"
                f"Magnitude ≥ 7.0: {get_magnitude_7_plus_count(filtered_df):,}"
            )
        )

    with col5:
        st.metric(
            label="🌊 Average Depth (km)",
            value=f"{get_average_depth(filtered_df):.2f}",
            border=True,
            help=f"Median Depth: {get_median_depth(filtered_df):.2f} km"
        )


    # Magnitude and Depth Charts
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Magnitude Distribution")

        magnitude_chart = create_magnitude_chart(filtered_df)

        st.plotly_chart(
            magnitude_chart,
            width="stretch",
            theme="streamlit"
        )

    with col2:
        st.subheader("Depth Distribution")

        depth_chart = create_depth_chart(filtered_df)

        st.plotly_chart(
            depth_chart,
            width="stretch",
            theme="streamlit"
        )


    #Magnitude / Depth Chart
    st.subheader("Magnitude vs Depth")

    magnitude_depth_chart = create_magnitude_depth_chart(filtered_df)

    st.plotly_chart(magnitude_depth_chart, width="stretch", theme="streamlit")


    # Daily and Monthly Earthquake Charts
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Daily Earthquake Activity")

        daily_chart = create_daily_earthquake_chart(filtered_df)

        st.plotly_chart(
            daily_chart,
            width="stretch",
            theme="streamlit"
        )

    with col2:
        st.subheader("Monthly Earthquake Activity")

        monthly_chart = create_monthly_earthquake_chart(filtered_df)

        st.plotly_chart(
            monthly_chart,
            width="stretch",
            theme="streamlit"
        )

    
    # Global Map
    st.subheader("Global Earthquake Map")

    map_type = st.radio(
        "Select Map View",
        ["Locations", "Density", "Depth"],
        horizontal=True,
        key="map_type"
    )

    show_fault_lines = st.checkbox(
        "Show Active Fault Lines",
         value=False
    )

    if map_type == "Locations":
        earthquake_map = create_earthquake_map(filtered_df)

        st.caption(
            f"Map displays {min(len(filtered_df), 1500):,} of "
            f"{len(filtered_df):,} matching earthquake records."
        )

    elif map_type == "Density":
        earthquake_map = create_density_map(filtered_df)

        st.caption(
            "Map displays earthquake concentration by geographic area."
        )

    else:
        earthquake_map = create_depth_map(filtered_df)

        st.caption(
            f"Map displays earthquake depth for "
            f"{min(len(filtered_df), 1500):,} records."
        )

    if show_fault_lines:
        earthquake_map = add_fault_lines(
            earthquake_map,
            get_fault_data()
        )

    st.plotly_chart(
        earthquake_map,
        width="stretch",
        theme="streamlit"
    )


    # Top 10 Largest Earthquakes
    st.subheader("Top 10 Largest Earthquakes")

    top_10 = get_top_10_largest_earthquakes(filtered_df)

    top_10_display = top_10[
        ["time", "mag", "depth", "place"]
    ].rename(columns={
        "time": "Date & Time",
        "mag": "Magnitude",
        "depth": "Depth (km)",
        "place": "Location"
    })

    st.dataframe(
        top_10_display,
        width="stretch",
        hide_index=True
    )

    top_10_csv = export_to_csv(top_10)

    st.download_button(
        label="Download Top 10 CSV",
        data=top_10_csv,
        file_name="top_10_largest_earthquakes.csv",
        mime="text/csv"
    )

    #Latest Earthquakes Table
    latest_earthquakes = filtered_df.sort_values(
        by="time",
        ascending=False
    ).head(10)

    st.subheader("Latest Earthquakes")

    column_names = {
        "time": "Date & Time",
        "latitude": "Latitude",
        "longitude": "Longitude",
        "depth": "Depth (km)",
        "mag": "Magnitude",
        "magType": "Magnitude Type",
        "nst": "Number of Stations",
        "gap": "Azimuthal Gap",
        "dmin": "Minimum Distance",
        "rms": "RMS",
        "net": "Network",
        "id": "Earthquake ID",
        "updated": "Last Updated",
        "place": "Location",
        "type": "Event Type",
        "horizontalError": "Horizontal Error",
        "depthError": "Depth Error",
        "magError": "Magnitude Error",
        "magNst": "Magnitude Stations",
        "status": "Review Status",
        "locationSource": "Location Source",
        "magSource": "Magnitude Source"
    }

    display_df = latest_earthquakes.rename(columns=column_names)

    st.dataframe(
        display_df,
        width="stretch",
        hide_index=True
    )

    st.subheader("Download Filtered Data")

    csv_data = export_to_csv(filtered_df)

    st.download_button(
        label="Download CSV",
        data=csv_data,
        file_name="earthquake_data.csv",
        mime="text/csv"
    )