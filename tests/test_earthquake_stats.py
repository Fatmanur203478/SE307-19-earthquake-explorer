import pandas as pd
import pytest

from earthquake_stats import (
    get_total_earthquakes,
    get_average_magnitude,
    get_max_magnitude,
    get_average_depth,
    get_max_depth,
    get_median_depth,
    get_magnitude_5_plus_count,
    get_magnitude_6_plus_count,
    get_magnitude_7_plus_count,
    get_top_10_largest_earthquakes,
    get_magnitude_category_counts,
    get_depth_category_counts,
    get_turkey_province_summary,
)


def test_basic_statistics(sample_df):
    assert get_total_earthquakes(sample_df) == 5
    assert get_average_magnitude(sample_df) == pytest.approx(5.1, abs=1e-2)
    assert get_max_magnitude(sample_df) == pytest.approx(7.1)
    assert get_average_depth(sample_df) == pytest.approx(92.86, abs=1e-2)
    assert get_max_depth(sample_df) == pytest.approx(350.0)
    assert get_median_depth(sample_df) == pytest.approx(18.0)


def test_cumulative_magnitude_counts(sample_df):
    assert get_magnitude_5_plus_count(sample_df) == 3
    assert get_magnitude_6_plus_count(sample_df) == 2
    assert get_magnitude_7_plus_count(sample_df) == 1


def test_top_10_ordering(sample_df):
    top = get_top_10_largest_earthquakes(sample_df)
    assert list(top["id"]) == ["eq4", "eq2", "eq3", "eq1", "eq5"]


def test_magnitude_category_counts(sample_df):
    counts = get_magnitude_category_counts(sample_df)
    assert counts == {
        "Below 2.5": 1,
        "2.5–3.9": 0,
        "4.0–4.9": 1,
        "5.0–5.9": 1,
        "6.0–6.9": 1,
        "7.0+": 1,
    }


def test_depth_category_counts(sample_df):
    counts = get_depth_category_counts(sample_df)
    assert counts == {
        "Shallow (<70 km)": 2,
        "Intermediate (70–300 km)": 1,
        "Deep (300+ km)": 1,
        "Unclassified (<0 / N/A)": 1,
    }


def test_depth_category_counts_empty():
    counts = get_depth_category_counts(pd.DataFrame())
    assert all(v == 0 for v in counts.values())


def test_turkey_province_summary(sample_df):
    summary = get_turkey_province_summary(sample_df)
    assert list(summary["province"]) == ["Izmir", "Kahramanmaras"]
    assert list(summary["total_earthquakes"]) == [2, 1]
    assert summary.loc[0, "max_magnitude"] == pytest.approx(5.3)
    assert summary.loc[1, "max_magnitude"] == pytest.approx(6.2)


def test_turkey_province_summary_empty_or_missing_column():
    assert get_turkey_province_summary(pd.DataFrame()).empty
    no_prov = pd.DataFrame({"mag": [4.0], "depth": [10.0]})
    assert get_turkey_province_summary(no_prov).empty
