"""Interactive detail cards for explicitly selected earthquake records."""

import pandas as pd
import streamlit as st


def _display(value, precision=None, suffix=""):
    """Return a readable fallback when USGS supplies missing values."""
    if value is None or pd.isna(value):
        return "N/A"
    if precision is not None:
        try:
            return f"{float(value):.{precision}f}{suffix}"
        except (ValueError, TypeError):
            return str(value)
    return str(value)


def _depth_label(depth):
    if pd.isna(depth) or depth < 0:
        return "Not classified"
    if depth < 70:
        return "Shallow (under 70 km)"
    if depth < 300:
        return "Intermediate (70–300 km)"
    return "Deep (300 km or more)"


def show_selected_event_details(filtered_df):
    """Let users choose up to three events and inspect source measurements.

    The table intentionally uses the 250 most recent records after the current
    dashboard filters; narrowing filters lets users find older events as well.
    """
    st.divider()
    with st.expander("🔎 Selected Event Analysis", expanded=False):
        st.write(
            "Select one or more rows to view detailed earthquake records "
            "and compare each event with the currently filtered dataset."
        )

        if filtered_df.empty:
            st.info("No records match the current filters.")
            return

        events = (
            filtered_df.sort_values("time", ascending=False)
            .drop_duplicates(subset=["id"])
            .head(250)
            .reset_index(drop=True)
        )
        visible_columns = [
            "time", "mag", "depth", "place", "country", "province", "id"
        ]
        visible_columns = [c for c in visible_columns if c in events.columns]
        display_table = events[visible_columns].rename(
            columns={
                "time": "Date & Time (UTC)",
                "mag": "Magnitude",
                "depth": "Depth (km)",
                "place": "Location",
                "country": "Country",
                "province": "Province",
                "id": "Event ID",
            }
        )

        st.caption(
            f"Showing the latest {len(events):,} matching records. "
            "Change the dashboard filters to find other events. "
            "Select up to three rows."
        )
        selection = st.dataframe(
            display_table,
            width="stretch",
            hide_index=True,
            on_select="rerun",
            selection_mode="multi-row",
            key="selected_earthquake_events",
        )
        indices = selection.selection.rows
        if len(indices) > 3:
            st.warning("Please select no more than three records. Showing the first three.")
            indices = indices[:3]
        if not indices:
            st.info("Choose a row above to open its detailed analysis card.")
            return

        mean_mag = filtered_df["mag"].dropna().mean()
        median_depth = filtered_df["depth"].dropna().median()
        valid_mags = filtered_df["mag"].dropna()

        for row_index in indices:
            event = events.iloc[row_index]
            place = _display(event.get("place"))
            event_time = pd.to_datetime(event.get("time"), utc=True, errors="coerce")
            formatted_time = (
                event_time.strftime("%d %B %Y, %H:%M:%S UTC")
                if not pd.isna(event_time) else "N/A"
            )
            mag = event.get("mag")
            depth = event.get("depth")
            magnitude_pct = (
                float((valid_mags < mag).mean() * 100)
                if not pd.isna(mag) and not valid_mags.empty else None
            )
            with st.container(border=True):
                st.markdown(f"#### M {_display(mag, 1)} — {place}")
                st.caption(f"🕒 {formatted_time}")
                c1, c2, c3, c4 = st.columns(4)
                with c1:
                    mag_delta = (
                        f"{float(mag - mean_mag):+.2f} vs filtered avg"
                        if not pd.isna(mag) and not pd.isna(mean_mag) else None
                    )
                    st.metric(
                        "Magnitude", _display(mag, 2),
                        delta=mag_delta, delta_color="off"
                    )
                with c2:
                    depth_delta = (
                        f"{float(depth - median_depth):+.1f} km vs median"
                        if not pd.isna(depth) and not pd.isna(median_depth) else None
                    )
                    st.metric(
                        "Depth", _display(depth, 1, " km"),
                        delta=depth_delta, delta_color="off"
                    )
                with c3:
                    st.metric("Country", _display(event.get("country")))
                with c4:
                    st.metric(
                        "Magnitude rank context",
                        _display(magnitude_pct, 1, "%"),
                    )
                st.caption(
                    "Magnitude rank context = percentage of matching records "
                    "with a strictly smaller magnitude; it is not a risk estimate."
                )
                st.write(f"**Depth category:** {_depth_label(depth)}")
                if not pd.isna(event.get("province")):
                    st.write(f"**Province:** {_display(event.get('province'))}")

                with st.expander("Technical record and measurement details"):
                    details = {
                        "Event ID": _display(event.get("id")),
                        "Event type": _display(event.get("type")),
                        "Review status": _display(event.get("status")),
                        "Magnitude type": _display(event.get("magType")),
                        "Network": _display(event.get("net")),
                        "Latitude": _display(event.get("latitude"), 4),
                        "Longitude": _display(event.get("longitude"), 4),
                        "Number of stations": _display(event.get("nst")),
                        "Magnitude error": _display(event.get("magError"), 3),
                        "Depth error": _display(event.get("depthError"), 2, " km"),
                        "Last updated (UTC)": _display(event.get("updated")),
                    }
                    st.table(pd.DataFrame(
                        {"Field": list(details.keys()), "Value": list(details.values())}
                    ).set_index("Field"))
