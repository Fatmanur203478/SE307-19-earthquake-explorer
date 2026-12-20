import io
import pandas as pd
import pytest

from data_loader import (
    convert_geojson_to_dataframe,
    merge_earthquake_data,
    load_uploaded_earthquake_csv,
    get_dataset_quality_report,
)


def test_convert_geojson_empty_features_preserves_schema():
    df = convert_geojson_to_dataframe({"features": []})
    assert df.empty
    assert "time" in df.columns
    assert "updated" in df.columns
    assert "mag" in df.columns


def test_convert_geojson_skips_invalid_features():
    payload = {
        "features": [
            {
                "id": "valid1",
                "properties": {"time": 1700000000000, "updated": 1700000100000, "mag": 4.5, "place": "Test"},
                "geometry": {"coordinates": [28.0, 41.0, 10.0]},
            },
            {
                "id": "bad_coords",
                "properties": {"time": 1700000000000, "mag": 3.0},
                "geometry": {"coordinates": [28.0]},
            },
            {
                "id": "missing_time",
                "properties": {"time": None, "mag": 3.0},
                "geometry": {"coordinates": [28.0, 41.0, 10.0]},
            },
        ]
    }
    df = convert_geojson_to_dataframe(payload)
    assert len(df) == 1
    assert df.loc[0, "id"] == "valid1"
    assert df.loc[0, "latitude"] == 41.0
    assert df.loc[0, "longitude"] == 28.0
    assert df.loc[0, "depth"] == 10.0


def test_merge_earthquake_data_deduplicates_and_sorts():
    existing = pd.DataFrame(
        [
            {"id": "a", "time": "2026-04-02T00:00:00Z", "updated": "2026-04-02T01:00:00Z", "mag": 4.0},
            {"id": "b", "time": "2026-04-01T00:00:00Z", "updated": "2026-04-01T01:00:00Z", "mag": 3.5},
        ]
    )
    incoming = pd.DataFrame(
        [
            {"id": "a", "time": "2026-04-02T00:00:00Z", "updated": "2026-04-03T00:00:00Z", "mag": 4.2},
            {"id": "c", "time": "2026-04-05T00:00:00Z", "updated": "2026-04-05T01:00:00Z", "mag": 5.1},
        ]
    )
    merged = merge_earthquake_data(existing, incoming)
    assert list(merged["id"]) == ["b", "a", "c"]
    assert merged.loc[merged["id"] == "a", "mag"].iloc[0] == pytest.approx(4.2)


def test_load_uploaded_csv_valid_and_warnings():
    csv_content = (
        "time,latitude,longitude,mag\n"
        "2026-04-01T12:00:00Z,41.0,29.0,4.3\n"
        "not-a-date,41.0,29.0,3.1\n"
    )
    df, warnings = load_uploaded_earthquake_csv(io.StringIO(csv_content))
    assert len(df) == 1
    assert df.loc[0, "place"] == "Unknown location"
    assert df.loc[0, "id"] == "uploaded_0"
    assert any("Skipped 1 row" in w for w in warnings)


def test_load_uploaded_csv_missing_required_columns():
    csv_content = "time,latitude,longitude\n2026-04-01T12:00:00Z,41.0,29.0\n"
    with pytest.raises(ValueError, match="missing required column"):
        load_uploaded_earthquake_csv(io.StringIO(csv_content))


def test_dataset_quality_report(sample_df, tmp_path):
    (tmp_path / "earthquakes.csv").write_text("id\neq1\n", encoding="utf-8")
    (tmp_path / "earthquakes_backup_20261220_120000.csv").write_text("id\neq1\n", encoding="utf-8")

    report = get_dataset_quality_report(sample_df, data_dir=tmp_path)
    assert report["total_records"] == 5
    assert report["unique_ids"] == 5
    assert report["duplicate_ids"] == 0
    assert report["unique_countries"] == 3
    assert report["matched_provinces"] == 2
    assert report["backup_files"] == ["earthquakes_backup_20261220_120000.csv"]
