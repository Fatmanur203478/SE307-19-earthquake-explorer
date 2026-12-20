import json
import pandas as pd

from export import (
    export_to_csv,
    export_to_json,
    export_summary_report,
    get_exportable_columns,
)


def test_export_strips_geometry_column(sample_df):
    df_with_geom = sample_df.copy()
    df_with_geom["geometry"] = "POINT (27.14 38.42)"

    exportable = get_exportable_columns(df_with_geom)
    assert "geometry" not in exportable

    csv_text = export_to_csv(df_with_geom)
    assert "geometry" not in csv_text.splitlines()[0]

    records = json.loads(export_to_json(df_with_geom))
    assert len(records) == len(sample_df)
    assert "geometry" not in records[0]


def test_export_column_selection(sample_df):
    cols = ["id", "mag", "place"]
    csv_text = export_to_csv(sample_df, columns=cols)
    header = csv_text.splitlines()[0].lstrip("\ufeff")
    assert header == "id,mag,place"

    records = json.loads(export_to_json(sample_df, columns=cols))
    assert list(records[0].keys()) == cols


def test_export_summary_report_contains_metrics_and_filters(sample_df):
    report = export_summary_report(
        sample_df,
        total_records=10,
        active_filters={"Country": "Türkiye", "Keyword": "Izmir"},
    )
    assert "# Earthquake Catalogue Explorer — Analysis Report" in report
    assert "**Country:** Türkiye" in report
    assert "50.0% (of 10)" in report
    assert "Top 10 Largest Earthquakes" in report
    assert "Tokyo, Japan" in report


def test_export_summary_report_empty():
    report = export_summary_report(pd.DataFrame(), total_records=0)
    assert "No earthquake records matched the selected filters." in report
