"""Data export helpers for CSV, JSON, and formatted summary reports."""

from datetime import datetime, timezone
import pandas as pd


INTERNAL_EXPORT_COLUMNS = {"geometry"}


def get_exportable_columns(df):
    """Return user-facing columns, excluding internal GeoDataFrame fields."""
    return [col for col in df.columns if col not in INTERNAL_EXPORT_COLUMNS]


def _prepare_export_dataframe(df, columns=None):
    """Return a clean plain DataFrame ready for serialization."""
    clean_df = pd.DataFrame(df).copy()

    drop_cols = [c for c in INTERNAL_EXPORT_COLUMNS if c in clean_df.columns]
    if drop_cols:
        clean_df = clean_df.drop(columns=drop_cols)

    if columns is not None:
        selected = [col for col in columns if col in clean_df.columns]
        if selected:
            clean_df = clean_df[selected]

    return clean_df.reset_index(drop=True)


def export_to_csv(df, columns=None):
    """Export earthquake records to UTF-8 BOM CSV without internal geometry."""
    export_df = _prepare_export_dataframe(df, columns=columns)
    return export_df.to_csv(index=False, encoding="utf-8-sig")


def export_to_json(df, columns=None):
    """Export earthquake records to pretty-printed JSON with ISO timestamps."""
    export_df = _prepare_export_dataframe(df, columns=columns)
    return export_df.to_json(
        orient="records",
        date_format="iso",
        indent=2,
        force_ascii=False,
    )


def _fmt_number(value, decimals=2, suffix=""):
    if value is None or pd.isna(value):
        return "N/A"
    return f"{float(value):,.{decimals}f}{suffix}"


def export_summary_report(filtered_df, total_records, active_filters=None):
    """Generate a readable Markdown summary report for the active selection."""
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    matched = len(filtered_df)
    coverage = (matched / total_records * 100) if total_records > 0 else 0.0

    lines = [
        "# Earthquake Catalogue Explorer — Analysis Report",
        "",
        f"**Generated:** {generated_at}",
        "",
        "## Active Filters",
        "",
    ]

    if active_filters:
        for label, val in active_filters.items():
            lines.append(f"- **{label}:** {val}")
    else:
        lines.append("- Default (all available records)")

    lines.extend(["", "## Summary Statistics", ""])

    if filtered_df.empty:
        lines.append("No earthquake records matched the selected filters.")
        return "\n".join(lines) + "\n"

    mags = filtered_df["mag"].dropna()
    depths = filtered_df["depth"].dropna() if "depth" in filtered_df.columns else pd.Series(dtype=float)

    avg_mag = mags.mean() if not mags.empty else None
    max_mag = mags.max() if not mags.empty else None
    avg_depth = depths.mean() if not depths.empty else None
    median_depth = depths.median() if not depths.empty else None

    mag_5_plus = int((mags >= 5.0).sum())
    mag_6_plus = int((mags >= 6.0).sum())
    mag_7_plus = int((mags >= 7.0).sum())

    lines.extend(
        [
            "| Metric | Value |",
            "|---|---|",
            f"| Total Matching Earthquakes | {matched:,} |",
            f"| Dataset Coverage | {coverage:.1f}% (of {total_records:,}) |",
            f"| Average Magnitude | {_fmt_number(avg_mag, 2)} |",
            f"| Maximum Magnitude | {_fmt_number(max_mag, 1)} |",
            f"| Average Depth | {_fmt_number(avg_depth, 2, ' km')} |",
            f"| Median Depth | {_fmt_number(median_depth, 2, ' km')} |",
            f"| Magnitude >= 5.0 | {mag_5_plus:,} |",
            f"| Magnitude >= 6.0 | {mag_6_plus:,} |",
            f"| Magnitude >= 7.0 | {mag_7_plus:,} |",
            "",
            "## Depth Category Breakdown",
            "",
        ]
    )

    shallow = int(((depths >= 0) & (depths < 70)).sum())
    intermediate = int(((depths >= 70) & (depths < 300)).sum())
    deep = int((depths >= 300).sum())
    unclassified = int(matched - shallow - intermediate - deep)

    lines.extend(
        [
            "| Depth Category | Count |",
            "|---|---|",
            f"| Shallow (0–70 km) | {shallow:,} |",
            f"| Intermediate (70–300 km) | {intermediate:,} |",
            f"| Deep (300+ km) | {deep:,} |",
            f"| Unclassified / Negative / Missing | {unclassified:,} |",
            "",
            "## Top 10 Largest Earthquakes",
            "",
            "| Date & Time (UTC) | Magnitude | Depth (km) | Location |",
            "|---|---:|---:|---|",
        ]
    )

    top_10 = filtered_df.nlargest(10, "mag")
    for _, row in top_10.iterrows():
        t_val = pd.to_datetime(row.get("time"), utc=True, errors="coerce")
        t_str = t_val.strftime("%Y-%m-%d %H:%M UTC") if not pd.isna(t_val) else "N/A"
        mag_str = _fmt_number(row.get("mag"), 1)
        depth_str = _fmt_number(row.get("depth"), 1)
        place_str = str(row.get("place") or "Unknown").replace("|", "/")
        lines.append(f"| {t_str} | {mag_str} | {depth_str} | {place_str} |")

    lines.extend(
        [
            "",
            "---",
            "*Note: This report summarizes historical USGS records for educational analysis only.*",
            "",
        ]
    )

    return "\n".join(lines)
