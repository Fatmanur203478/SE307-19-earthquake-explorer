import io
import base64
import pandas as pd
import streamlit as st
from data_loader import (
    load_earthquake_data,
    update_earthquake_archive,
    load_uploaded_earthquake_csv,
    get_dataset_quality_report,
)
from charts import (
    create_magnitude_chart,
    create_depth_chart,
    create_magnitude_depth_chart,
    create_daily_earthquake_chart,
    create_monthly_earthquake_chart,
    create_magnitude_category_chart,
    create_depth_category_chart,
    create_turkey_province_chart,
)
from map_view import (
    create_earthquake_map,
    create_density_map,
    create_depth_map,
    create_timeline_map,
    create_turkey_province_choropleth,
)
from filters import (
    filter_by_magnitude_range,
    filter_by_depth,
    filter_by_date,
    filter_by_country,
    filter_by_region,
    filter_by_province,
    filter_by_keyword,
)
from location_parser import add_location_columns
from fault_lines import add_fault_lines
from export import (
    export_to_csv,
    export_to_json,
    export_summary_report,
    get_exportable_columns,
)
from earthquake_stats import (
    get_total_earthquakes,
    get_average_magnitude,
    get_max_magnitude,
    get_average_depth,
    get_median_depth,
    get_magnitude_5_plus_count,
    get_magnitude_6_plus_count,
    get_magnitude_7_plus_count,
    get_top_10_largest_earthquakes,
    get_turkey_province_summary,
)
from geospatial import (
    load_turkey_provinces,
    load_turkey_provinces_geojson,
    match_earthquakes_to_provinces,
)
from comparison import compare_periods, get_country_summary
import plotly.express as px
from event_analysis import show_selected_event_details


def png_chart_config(filename):
    """Allow descriptive, high-resolution PNG exports via Plotly camera tool."""
    return {
        "displaylogo": False,
        "toImageButtonOptions": {
            "format": "png",
            "filename": filename,
            "height": 900,
            "width": 1400,
            "scale": 2,
        },
    }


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
def get_enriched_data():
    df = get_data()
    df = add_location_columns(df)

    provinces = load_turkey_provinces()
    df = match_earthquakes_to_provinces(df, provinces)

    return df


@st.cache_data
def get_enriched_uploaded_data(file_bytes):
    uploaded_df, warnings = load_uploaded_earthquake_csv(io.BytesIO(file_bytes))
    uploaded_df = add_location_columns(uploaded_df)

    provinces = load_turkey_provinces()
    uploaded_df = match_earthquakes_to_provinces(uploaded_df, provinces)

    return uploaded_df, warnings


@st.cache_data
def get_turkey_provinces_geojson():
    return load_turkey_provinces_geojson()


@st.cache_data
def get_province_names():
    provinces = load_turkey_provinces()
    return sorted(
        provinces["name_en"].dropna().unique().tolist()
    )


# Resolve active dataset (default archive or user-uploaded CSV)
active_dataset_label = "Default USGS Archive (data/earthquakes.csv)"
upload_warnings = []
upload_error = None

if st.session_state.get("custom_csv_bytes"):
    try:
        df, upload_warnings = get_enriched_uploaded_data(
            st.session_state["custom_csv_bytes"]
        )
        active_dataset_label = (
            f"Uploaded CSV ({st.session_state.get('custom_csv_name', 'custom.csv')})"
        )
    except ValueError as error:
        upload_error = str(error)
        st.session_state.pop("custom_csv_bytes", None)
        st.session_state.pop("custom_csv_name", None)
        df = get_enriched_data()
else:
    df = get_enriched_data()

if st.session_state.pop("refresh_success", False):
    st.success("Earthquake data successfully refreshed!")

if upload_error:
    st.error(f"Uploaded CSV could not be loaded: {upload_error}")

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
min_date = df["time"].min().date()
max_date = df["time"].max().date()

# Keep persisted date selection within the active dataset's bounds
if "filter_date" in st.session_state:
    saved_dates = st.session_state["filter_date"]
    if isinstance(saved_dates, (tuple, list)) and len(saved_dates) == 2:
        if saved_dates[0] < min_date or saved_dates[1] > max_date:
            st.session_state["filter_date"] = (min_date, max_date)
    else:
        st.session_state["filter_date"] = (min_date, max_date)


def reset_all_filters():
    st.session_state["filter_country"] = "All"
    st.session_state["filter_region"] = "All"
    st.session_state["filter_province"] = "All"
    st.session_state["filter_keyword"] = ""
    st.session_state["filter_mag_range"] = (-1.5, 10.0)
    st.session_state["filter_depth"] = (-5.0, 700.0)
    st.session_state["filter_date"] = (min_date, max_date)


filters_col, menu_col, upload_col, refresh_col = st.columns([1, 1, 1, 1])

with filters_col:
    with st.popover("⚙ Filters", use_container_width=True):

        st.markdown("#### 🌍 Filters")

        # Location Keyword Search
        search_keyword = st.text_input(
            "Search Location / Keyword",
            placeholder="e.g. Marmara, Tokyo, Alaska...",
            key="filter_keyword",
        )

        # Country Filter
        countries = sorted(df["country"].dropna().unique().tolist())
        if (
            "filter_country" in st.session_state
            and st.session_state["filter_country"] not in ["All"] + countries
        ):
            st.session_state["filter_country"] = "All"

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

        if (
            "filter_region" in st.session_state
            and st.session_state["filter_region"] not in ["All"] + regions
        ):
            st.session_state["filter_region"] = "All"

        selected_region = st.selectbox(
            "Region",
            options=["All"] + regions,
            key="filter_region"
        )

        # Province Filter
        if selected_country == "Türkiye":
            provinces_list = get_province_names()

            selected_province = st.selectbox(
                "Province",
                options=["All"] + provinces_list,
                key="filter_province"
            )
        else:
            selected_province = "All"

        # Magnitude Range Filter
        min_mag, max_mag = st.slider(
            "Magnitude Range",
            min_value=-1.5,
            max_value=10.0,
            value=(-1.5, 10.0),
            step=0.1,
            key="filter_mag_range"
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

        st.button(
            "↺ Reset Filters",
            on_click=reset_all_filters,
            use_container_width=True,
        )


with menu_col:
    with st.popover("☰ Menu", use_container_width=True):

        st.markdown("### Navigation")

        st.markdown("**Visualizations**")
        st.markdown("[Charts & Visualizations](#charts-and-visualizations)")

        st.markdown("**Maps & Regional Insights**")
        st.markdown("[Global Earthquake Map](#global-earthquake-map)")
        st.markdown("[Turkey Province Analysis](#turkey-province-analysis)")

        st.markdown("**Earthquake Records & Exports**")
        st.markdown("[Top 10 Largest Earthquakes](#top-10-largest-earthquakes)")
        st.markdown("[Latest Earthquakes](#latest-earthquakes)")
        st.markdown("[Download & Reports](#download-and-reports)")
        st.markdown("[Dataset & Data Quality](#data-quality-overview)")

        st.markdown("**Comparisons**")
        st.markdown("[Period Comparison](#period-comparison)")
        st.markdown("[Regional Comparison](#regional-comparison)")


with upload_col:
    with st.popover("📂 Custom CSV", use_container_width=True):
        st.markdown("#### Upload USGS-style CSV")
        st.caption(
            "Required columns: `time`, `latitude`, `longitude`, `mag`. "
            "Optional columns such as `depth`, `place`, and `id` are also supported."
        )
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=["csv"],
            key="custom_csv_uploader",
        )
        if uploaded_file is not None:
            file_bytes = uploaded_file.getvalue()
            if (
                st.session_state.get("custom_csv_bytes") != file_bytes
                or st.session_state.get("custom_csv_name") != uploaded_file.name
            ):
                st.session_state["custom_csv_bytes"] = file_bytes
                st.session_state["custom_csv_name"] = uploaded_file.name
                st.rerun()

        if st.session_state.get("custom_csv_bytes"):
            st.success(
                f"Active: {st.session_state.get('custom_csv_name', 'custom.csv')}"
            )
            if st.button(
                "↩ Use Default USGS Archive",
                use_container_width=True,
                key="revert_default_dataset",
            ):
                st.session_state.pop("custom_csv_bytes", None)
                st.session_state.pop("custom_csv_name", None)
                st.rerun()


with refresh_col:

    if st.button("🔄 Refresh Data", use_container_width=True):

        try:
            with st.spinner("Updating earthquake data from USGS..."):

                update_earthquake_archive()

                # Clear cached data
                get_data.clear()
                get_enriched_data.clear()

                # Switch back to default archive after refresh
                st.session_state.pop("custom_csv_bytes", None)
                st.session_state.pop("custom_csv_name", None)

                # Store success message
                st.session_state["refresh_success"] = True

                # Reload the dashboard
                st.rerun()

        except Exception as error:
            st.error(f"Data update failed: {error}")

@st.cache_data
def get_background_image():
    with open("background/earth.jpg", "rb") as image_file:
        return base64.b64encode(image_file.read()).decode()


image_base64 = get_background_image()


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

filtered_df = filter_by_province(
    filtered_df,
    selected_province
)

filtered_df = filter_by_keyword(
    filtered_df,
    search_keyword
)

filtered_df = filter_by_magnitude_range(filtered_df, min_mag, max_mag)

filtered_df = filter_by_depth(
    filtered_df,
    min_depth,
    max_depth
)

comparison_df = filtered_df.copy()

filtered_df = filter_by_date(
    filtered_df,
    start_date,
    end_date
)

# Summarize active filters for visibility and exported reports
active_filters = {}
if st.session_state.get("custom_csv_bytes"):
    active_filters["Dataset"] = active_dataset_label
if selected_country != "All":
    active_filters["Country"] = selected_country
if selected_region != "All":
    active_filters["Region"] = selected_region
if selected_province != "All":
    active_filters["Province"] = selected_province
if search_keyword and search_keyword.strip():
    active_filters["Keyword"] = search_keyword.strip()
if (min_mag, max_mag) != (-1.5, 10.0):
    active_filters["Magnitude"] = f"{min_mag:.1f} – {max_mag:.1f}"
if (min_depth, max_depth) != (-5.0, 700.0):
    active_filters["Depth"] = f"{min_depth:.0f} – {max_depth:.0f} km"
if (start_date, end_date) != (min_date, max_date):
    active_filters["Date Range"] = (
        f"{start_date:%Y-%m-%d} to {end_date:%Y-%m-%d}"
    )

if upload_warnings:
    for warning_msg in upload_warnings:
        st.info(f"CSV validation note: {warning_msg}")

if active_filters:
    summary_badges = "  |  ".join(
        f"**{k}:** {v}" for k, v in active_filters.items()
    )
    st.caption(f"🔎 Active filters — {summary_badges}")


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

        )

    with col5:
        st.metric(
            label="🌊 Average Depth (km)",
            value=f"{get_average_depth(filtered_df):.2f}",
            border=True,

        )

    st.markdown(
    '<div id="charts-and-visualizations"></div>',
    unsafe_allow_html=True
)

    st.caption(
        "📷 Download PNG: hover over a chart, then click its "
        "camera icon in the upper-right Plotly toolbar."
    )

    # Magnitude and Depth Charts
    col1, col2 = st.columns(2)

    with col1:

        if "show_magnitude_info" not in st.session_state:
            st.session_state.show_magnitude_info = False

        title_col, info_col = st.columns(
            [5, 1],
            vertical_alignment="center"
        )

        with title_col:
            st.subheader("Magnitude Distribution")

        with info_col:
            if st.button("ℹ️", key="magnitude_info_button"):
                st.session_state.show_magnitude_info = (
                    not st.session_state.show_magnitude_info
                )


        magnitude_chart = create_magnitude_chart(filtered_df)

        st.plotly_chart(

            magnitude_chart,

            width="stretch",

            theme="streamlit",

            config=png_chart_config("magnitude_distribution"),

        )

        if st.session_state.show_magnitude_info:
            st.caption(
                "Each bar shows the number of earthquakes "
                "within a magnitude range."
            )

            st.caption(
                f"**Magnitude ≥ 5.0:** {get_magnitude_5_plus_count(filtered_df):,}  |  "
                f"**≥ 6.0:** {get_magnitude_6_plus_count(filtered_df):,}  |  "
                f"**≥ 7.0:** {get_magnitude_7_plus_count(filtered_df):,}"
            )

            st.caption(
                "These counts are cumulative. A magnitude 7.0+ "
                "earthquake is also included in the 5.0+ and 6.0+ counts."
            )


    with col2:

        if "show_depth_info" not in st.session_state:
            st.session_state.show_depth_info = False

        title_col, info_col = st.columns(
            [5, 1],
            vertical_alignment="center"
        )

        with title_col:
            st.subheader("Depth Distribution")

        with info_col:
            if st.button("ℹ️", key="depth_info_button"):
                st.session_state.show_depth_info = (
                    not st.session_state.show_depth_info
                )


        depth_chart = create_depth_chart(filtered_df)

        st.plotly_chart(

            depth_chart,

            width="stretch",

            theme="streamlit",

            config=png_chart_config("depth_distribution"),

        )

        if st.session_state.show_depth_info:
            st.caption(
                "Each bar shows how many earthquakes occurred "
                "within a specific depth range, measured in kilometres."
            )

            st.caption(
                f"**Median Depth:** {get_median_depth(filtered_df):.2f} km"
            )

            st.caption(
                "Median depth is the middle depth value. "
                "Half of the recorded earthquake depths are at or "
                "below this value."
            )


    # Magnitude Category Analysis & Depth Category Analysis
    cat_col1, cat_col2 = st.columns(2)

    with cat_col1:
        category_title_col, category_info_col = st.columns(
            [6, 1],
            vertical_alignment="center"
        )

        with category_title_col:
            st.subheader("Magnitude Category Analysis")

        with category_info_col:
            with st.popover("ℹ️"):
                st.markdown("**How to read this chart**")
                st.write(
                    "Each bar shows the number of earthquakes "
                    "recorded within a specific magnitude range."
                )
                st.write(
                    "Each earthquake belongs to only one category."
                )
                st.caption(
                    "The chart automatically updates when "
                    "earthquake filters are changed."
                )

        category_chart = create_magnitude_category_chart(filtered_df)

        st.plotly_chart(
            category_chart,
            width="stretch",
            theme="streamlit",
            config=png_chart_config("magnitude_category_analysis"),
        )

    with cat_col2:
        depth_cat_title_col, depth_cat_info_col = st.columns(
            [6, 1],
            vertical_alignment="center"
        )

        with depth_cat_title_col:
            st.subheader("Depth Category Analysis")

        with depth_cat_info_col:
            with st.popover("ℹ️"):
                st.markdown("**USGS Depth Classification**")
                st.write(
                    "- **Shallow:** 0 – 70 km\n"
                    "- **Intermediate:** 70 – 300 km\n"
                    "- **Deep:** 300 km and deeper"
                )
                st.caption(
                    "Shallow earthquakes generally cause stronger surface shaking "
                    "for the same magnitude."
                )

        depth_category_chart = create_depth_category_chart(filtered_df)

        st.plotly_chart(
            depth_category_chart,
            width="stretch",
            theme="streamlit",
            config=png_chart_config("depth_category_analysis"),
        )

    #Magnitude / Depth Chart
    st.subheader("Magnitude vs Depth")

    magnitude_depth_chart = create_magnitude_depth_chart(filtered_df)

    st.plotly_chart(

        magnitude_depth_chart,

        width="stretch",

        theme="streamlit",

        config=png_chart_config("magnitude_vs_depth"),

    )


    # Daily and Monthly Earthquake Charts
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Daily Earthquake Activity")

        daily_chart = create_daily_earthquake_chart(filtered_df)

        st.plotly_chart(

            daily_chart,

            width="stretch",

            theme="streamlit",

            config=png_chart_config("daily_earthquake_activity"),

        )

    with col2:
        st.subheader("Monthly Earthquake Activity")

        monthly_chart = create_monthly_earthquake_chart(filtered_df)

        st.plotly_chart(

            monthly_chart,

            width="stretch",

            theme="streamlit",

            config=png_chart_config("monthly_earthquake_activity"),

        )


    # Global Map
    st.markdown(
        '<div id="global-earthquake-map"></div>',
        unsafe_allow_html=True
    )
    st.subheader("Global Earthquake Map")

    map_type = st.radio(
        "Select Map View",
        ["Locations", "Density", "Depth", "Timeline"],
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

    elif map_type == "Depth":
        earthquake_map = create_depth_map(filtered_df)

        st.caption(
            f"Map displays earthquake depth for "
            f"{min(len(filtered_df), 1500):,} records."
        )

    else:
        earthquake_map = create_timeline_map(filtered_df)

        st.caption(
            f"Map animates earthquake locations over time "
            f"({min(len(filtered_df), 1500):,} records). "
            f"Use the play button below the map."
        )

    if show_fault_lines:
        earthquake_map = add_fault_lines(earthquake_map)

        # Keep the fault-line legend readable on the dark background
        earthquake_map.update_layout(
            legend=dict(font=dict(color="#F2E8D5"))
        )

    st.plotly_chart(

        earthquake_map,

        width="stretch",

        theme="streamlit",

        config=png_chart_config("earthquake_map"),

    )

    # Turkey Province Analysis
    st.markdown(
        '<div id="turkey-province-analysis"></div>',
        unsafe_allow_html=True
    )
    st.divider()

    with st.expander(
        "🇹🇷 Turkey Province Analysis",
        expanded=(selected_country == "Türkiye"),
    ):
        province_summary = get_turkey_province_summary(filtered_df)

        if province_summary.empty:
            st.info(
                "No earthquakes within Turkish province boundaries match the "
                "current filters."
            )
        else:
            st.caption(
                f"Matched {int(province_summary['total_earthquakes'].sum()):,} "
                f"earthquake(s) across {len(province_summary)} Turkish province(s) "
                "using official GeoJSON province boundaries."
            )

            tr_col1, tr_col2 = st.columns(2)

            with tr_col1:
                st.markdown("#### Top 10 Most Active Provinces")
                province_bar = create_turkey_province_chart(
                    province_summary, top_n=10
                )
                st.plotly_chart(
                    province_bar,
                    width="stretch",
                    theme="streamlit",
                    config=png_chart_config("turkey_top_provinces"),
                )

            with tr_col2:
                st.markdown("#### Turkey Province Earthquake Map")
                turkey_geojson = get_turkey_provinces_geojson()
                province_map = create_turkey_province_choropleth(
                    province_summary, turkey_geojson
                )
                st.plotly_chart(
                    province_map,
                    width="stretch",
                    theme="streamlit",
                    config=png_chart_config("turkey_province_choropleth"),
                )

            province_display = province_summary.rename(
                columns={
                    "province": "Province",
                    "total_earthquakes": "Earthquakes",
                    "average_magnitude": "Avg Magnitude",
                    "max_magnitude": "Max Magnitude",
                    "average_depth": "Avg Depth (km)",
                }
            )
            st.dataframe(
                province_display,
                width="stretch",
                hide_index=True,
            )

            st.download_button(
                label="Download Turkey Province Summary CSV",
                data=export_to_csv(province_summary),
                file_name="turkey_province_summary.csv",
                mime="text/csv",
                key="download_turkey_province_csv",
            )


    # Top 10 Largest Earthquakes
    st.markdown(
        '<div id="top-10-largest-earthquakes"></div>',
        unsafe_allow_html=True
    )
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
    st.markdown(
        '<div id="latest-earthquakes"></div>',
        unsafe_allow_html=True
    )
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

    # Event-level drill-down uses the same filtered data as charts and maps.
    show_selected_event_details(filtered_df)

    st.markdown(
        '<div id="download-and-reports"></div>',
        unsafe_allow_html=True
    )
    st.divider()
    st.subheader("Download Filtered Data & Reports")

    exportable_cols = get_exportable_columns(filtered_df)
    selected_export_cols = st.multiselect(
        "Select columns for CSV / JSON export",
        options=exportable_cols,
        default=exportable_cols,
        key="export_selected_columns",
        help="Internal map geometry fields are excluded automatically.",
    )
    cols_to_export = selected_export_cols if selected_export_cols else exportable_cols

    csv_data = export_to_csv(filtered_df, columns=cols_to_export)
    json_data = export_to_json(filtered_df, columns=cols_to_export)
    report_md = export_summary_report(
        filtered_df,
        total_records=len(df),
        active_filters=active_filters,
    )

    dl_col1, dl_col2, dl_col3 = st.columns(3)

    with dl_col1:
        st.download_button(
            label="📄 Download CSV",
            data=csv_data,
            file_name="earthquake_data.csv",
            mime="text/csv",
            use_container_width=True,
        )

    with dl_col2:
        st.download_button(
            label="🧾 Download JSON",
            data=json_data,
            file_name="earthquake_data.json",
            mime="application/json",
            use_container_width=True,
        )

    with dl_col3:
        st.download_button(
            label="📝 Download Summary Report (.md)",
            data=report_md,
            file_name="earthquake_analysis_report.md",
            mime="text/markdown",
            use_container_width=True,
        )

    # Earthquake Period Comparison
    st.markdown(
        '<div id="period-comparison"></div>',
        unsafe_allow_html=True
    )

    st.divider()

    with st.expander("📅 Earthquake Period Comparison", expanded=False):

        st.write(
            "Select two date ranges to compare earthquake activity."
        )

        period_col1, period_col2 = st.columns(2)

        with period_col1:
            st.markdown("#### Period A")

            dates_a = st.date_input(
                "Select Period A",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date,
                key="comparison_dates_a"
            )

        with period_col2:
            st.markdown("#### Period B")

            dates_b = st.date_input(
                "Select Period B",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date,
                key="comparison_dates_b"
            )

        # Compare the selected periods
        if st.button(
            "🔍 Compare Periods",
            type="primary",
            key="compare_periods_button"
        ):

            if len(dates_a) != 2 or len(dates_b) != 2:
                st.warning(
                    "Please select a start and end date for both periods."
                )

            else:
                results = compare_periods(
                    comparison_df,
                    dates_a[0],
                    dates_a[1],
                    dates_b[0],
                    dates_b[1]
                )

                st.markdown("### Comparison Results")

                period_a = results["period_a"]
                period_b = results["period_b"]

                st.caption(
                    f"Period A: {dates_a[0]:%d.%m.%Y} - "
                    f"{dates_a[1]:%d.%m.%Y}  |  "
                    f"Period B: {dates_b[0]:%d.%m.%Y} - "
                    f"{dates_b[1]:%d.%m.%Y}"
                )

                def format_value(value, decimals=2):
                    if value is None:
                        return "N/A"
                    return f"{value:,.{decimals}f}"

                comparison_table = {
                    "Metric": [
                        "Total Earthquakes",
                        "Daily Average",
                        "Average Magnitude",
                        "Maximum Magnitude",
                        "Average Depth (km)"
                    ],
                    "Period A": [
                        f"{period_a['total']:,}",
                        format_value(period_a["daily_average"]),
                        format_value(period_a["average_magnitude"]),
                        format_value(period_a["max_magnitude"], 1),
                        format_value(period_a["average_depth"])
                    ],
                    "Period B": [
                        f"{period_b['total']:,}",
                        format_value(period_b["daily_average"]),
                        format_value(period_b["average_magnitude"]),
                        format_value(period_b["max_magnitude"], 1),
                        format_value(period_b["average_depth"])
                    ]
                }

                st.table(comparison_table)

                # Daily Average Comparison Chart
                chart_title_col, chart_info_col = st.columns(
                    [8, 1],
                    vertical_alignment="center"
                )

                with chart_title_col:
                    st.markdown("#### Daily Average Comparison")

                with chart_info_col:
                    with st.popover("ℹ️"):
                        st.markdown("**How to read this chart**")

                        st.write(
                            "Each bar shows the average number of "
                            "earthquake records per day in the selected period."
                        )

                        st.write(
                            f"**Period A:** {period_a['daily_average']:.2f} "
                            "earthquakes/day"
                        )

                        st.write(
                            f"**Period B:** {period_b['daily_average']:.2f} "
                            "earthquakes/day"
                        )

                        st.caption(
                            f"Daily Average Difference (B - A): "
                            f"{results['daily_average_difference']:+.2f} "
                            "earthquakes/day."
                        )

                daily_avg_chart = px.bar(
                    x=["Period A", "Period B"],
                    y=[
                        period_a["daily_average"],
                        period_b["daily_average"]
                    ],
                    color=["Period A", "Period B"],
                    color_discrete_map={
                        "Period A": "#4C9BE8",
                        "Period B": "#20BFA9"
                    },
                    labels={
                        "x": "Period",
                        "y": "Earthquakes per Day"
                    }
                )

                daily_avg_chart.update_traces(
                    texttemplate="%{y:.2f}",
                    textposition="outside"
                )

                daily_avg_chart.update_traces(
                    hovertemplate=(
                        "<b>%{x}</b><br>"
                        "Earthquakes per day: %{y:.2f}"
                        "<extra></extra>"
                    )
                )

                daily_avg_chart.update_layout(
                    showlegend=False,
                    yaxis_range=[
                        0,
                        max(
                            period_a["daily_average"],
                            period_b["daily_average"],
                            1
                        ) * 1.2
                    ],
                    font=dict(color="#E6EAF0", size=14)
                )

                st.plotly_chart(
                    daily_avg_chart,
                    width="stretch",
                    theme="streamlit",
                    config=png_chart_config("daily_average_comparison"),
                )

                st.info(
                    f"Total Difference (B - A): "
                    f"{results['total_difference']:+,} earthquakes"
                )


# Regional Earthquake Comparison
st.markdown(
    '<div id="regional-comparison"></div>',
    unsafe_allow_html=True
)

st.divider()

with st.expander("🌍 Regional Earthquake Comparison", expanded=False):

    st.write("Select two countries to compare earthquake records.")

    st.caption(
        "This comparison uses the full earthquake dataset "
        "and is independent of the dashboard filters."
    )

    countries = sorted(df["country"].dropna().unique().tolist())

    if len(countries) < 2:
        st.warning("Not enough countries available for comparison.")

    else:
        country_col1, country_col2 = st.columns(2)

        with country_col1:
            country_a = st.selectbox(
                "Country A",
                countries,
                index=countries.index("Japan") if "Japan" in countries else 0,
                key="comparison_country_a"
            )

        with country_col2:
            country_b = st.selectbox(
                "Country B",
                countries,
                index=countries.index("Türkiye") if "Türkiye" in countries else 1,
                key="comparison_country_b"
            )

        if st.button("🔍 Compare Countries", key="compare_countries"):

            if country_a == country_b:
                st.warning("Please select two different countries.")

            else:
                result_a = get_country_summary(df, country_a)
                result_b = get_country_summary(df, country_b)

                def format_country_value(value, decimals=2):
                    if value is None:
                        return "N/A"
                    return f"{value:,.{decimals}f}"

                comparison_table = {
                    "Metric": [
                        "Total Earthquakes",
                        "Average Magnitude",
                        "Maximum Magnitude",
                        "Average Depth (km)"
                    ],
                    country_a: [
                        f"{result_a['total']:,}",
                        format_country_value(result_a["average_magnitude"]),
                        format_country_value(result_a["max_magnitude"], 1),
                        format_country_value(result_a["average_depth"])
                    ],
                    country_b: [
                        f"{result_b['total']:,}",
                        format_country_value(result_b["average_magnitude"]),
                        format_country_value(result_b["max_magnitude"], 1),
                        format_country_value(result_b["average_depth"])
                    ]
                }

                st.markdown("### Regional Comparison Results")
                st.table(comparison_table)

                # Country Earthquake Count Comparison Chart

                country_title_col, country_info_col = st.columns(
                    [8, 1],
                    vertical_alignment="center"
                )

                with country_title_col:
                    st.markdown("#### Earthquake Count Comparison")

                with country_info_col:
                    with st.popover("ℹ️"):
                        st.markdown("**How to read this chart**")

                        st.write(
                            "Each bar represents the number of earthquake "
                            "records assigned to the selected country."
                        )

                        st.write(
                            f"**{country_a}:** {result_a['total']:,} records"
                        )

                        st.write(
                            f"**{country_b}:** {result_b['total']:,} records"
                        )

                        difference = result_b["total"] - result_a["total"]

                        st.caption(
                            f"Difference ({country_b} - {country_a}): "
                            f"{difference:+,} records."
                        )

                        st.caption(
                            "Results reflect the available dataset and "
                            "country classification, not all earthquakes "
                            "that occurred in each country."
                        )


                country_chart = px.bar(
                    x=[country_a, country_b],
                    y=[result_a["total"], result_b["total"]],
                    color=[country_a, country_b],
                    color_discrete_map={
                        country_a: "#4C9BE8",
                        country_b: "#20BFA9"
                    },
                    labels={
                        "x": "Country",
                        "y": "Number of Earthquake Records"
                    }
                )

                country_chart.update_traces(
                    texttemplate="%{y:,}",
                    textposition="outside",
                    hovertemplate=(
                        "<b>%{x}</b><br>"
                        "Earthquake Records: %{y:,}"
                        "<extra></extra>"
                    )
                )

                country_chart.update_layout(
                    height=350,
                    showlegend=False,
                    margin=dict(l=10, r=10, t=30, b=10)
                )

                st.plotly_chart(

                    country_chart,

                    width="stretch",

                    theme="streamlit",

                    config=png_chart_config("country_earthquake_comparison"),

                )


# Dataset & Data Quality Overview
st.markdown(
    '<div id="data-quality-overview"></div>',
    unsafe_allow_html=True
)

st.divider()

with st.expander("🩺 Dataset & Data Quality Overview", expanded=False):
    st.caption(f"Active dataset: **{active_dataset_label}**")

    quality = get_dataset_quality_report(df)

    q_col1, q_col2, q_col3, q_col4 = st.columns(4)

    with q_col1:
        st.metric(
            "Total Archive Records",
            f"{quality['total_records']:,}",
            border=True,
        )

    with q_col2:
        dup_label = (
            "No duplicates"
            if quality["duplicate_ids"] == 0
            else f"{quality['duplicate_ids']:,} duplicate ID(s)"
        )
        st.metric(
            "Unique Event IDs",
            f"{quality['unique_ids']:,}",
            delta=dup_label,
            delta_color="normal" if quality["duplicate_ids"] == 0 else "inverse",
            border=True,
        )

    with q_col3:
        st.metric(
            "Countries / TR Provinces",
            f"{quality['unique_countries']:,} / {quality['matched_provinces']:,}",
            border=True,
        )

    with q_col4:
        size_str = (
            f"{quality['archive_size_mb']:.2f} MB"
            if quality["archive_size_mb"] is not None
            else "N/A"
        )
        st.metric(
            "Local Archive / Backups",
            size_str,
            delta=f"{len(quality['backup_files'])} backup(s)",
            delta_color="off",
            border=True,
        )

    if quality["date_min"] is not None and quality["date_max"] is not None:
        st.write(
            f"**Time Coverage (UTC):** "
            f"{quality['date_min']:%Y-%m-%d %H:%M} — "
            f"{quality['date_max']:%Y-%m-%d %H:%M}"
        )

    if quality["missing_summary"]:
        st.markdown("#### Missing Values by Column")
        st.dataframe(
            pd.DataFrame(quality["missing_summary"]),
            width="stretch",
            hide_index=True,
        )

    if quality["backup_files"]:
        st.markdown("#### Local Archive Backups")
        st.caption(
            "Created automatically before each USGS live data refresh."
        )
        st.write(", ".join(f"`{name}`" for name in quality["backup_files"][:10]))
    else:
        st.caption(
            "No local backup files yet. A timestamped backup is created "
            "automatically whenever you click **Refresh Data**."
        )



