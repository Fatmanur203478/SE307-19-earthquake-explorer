from datetime import date
import pytest

from comparison import get_period_summary, compare_periods, get_country_summary


def test_get_period_summary_invalid_range(sample_df):
    with pytest.raises(ValueError, match="Start date cannot be after end date"):
        get_period_summary(sample_df, date(2026, 5, 1), date(2026, 4, 1))


def test_get_period_summary_empty_period(sample_df):
    summary = get_period_summary(sample_df, date(2025, 1, 1), date(2025, 1, 10))
    assert summary["total"] == 0
    assert summary["daily_average"] == 0.0
    assert summary["average_magnitude"] is None


def test_compare_periods(sample_df):
    result = compare_periods(
        sample_df,
        date(2026, 4, 1),
        date(2026, 4, 30),
        date(2026, 5, 1),
        date(2026, 5, 31),
    )
    assert result["period_a"]["total"] == 3
    assert result["period_b"]["total"] == 2
    assert result["total_difference"] == -1


def test_get_country_summary(sample_df):
    summary = get_country_summary(sample_df, "Türkiye")
    assert summary["total"] == 3
    assert summary["max_magnitude"] == pytest.approx(6.2)
    assert summary["average_magnitude"] == pytest.approx(5.43, abs=1e-2)
