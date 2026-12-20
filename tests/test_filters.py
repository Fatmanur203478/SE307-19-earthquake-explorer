from filters import (
    filter_by_magnitude,
    filter_by_magnitude_range,
    filter_by_depth,
    filter_by_date,
    filter_by_country,
    filter_by_region,
    filter_by_province,
    filter_by_keyword,
)


def test_filter_by_magnitude(sample_df):
    result = filter_by_magnitude(sample_df, 5.0)
    assert list(result["id"]) == ["eq2", "eq3", "eq4"]


def test_filter_by_magnitude_range(sample_df):
    result = filter_by_magnitude_range(sample_df, 4.5, 6.5)
    assert list(result["id"]) == ["eq1", "eq2", "eq3"]


def test_filter_by_depth(sample_df):
    result = filter_by_depth(sample_df, 0.0, 100.0)
    assert list(result["id"]) == ["eq1", "eq2", "eq3"]


def test_filter_by_date_includes_full_end_day(sample_df):
    result = filter_by_date(sample_df, "2026-04-01", "2026-04-02")
    assert list(result["id"]) == ["eq1", "eq2"]


def test_filter_by_country_and_all(sample_df):
    assert len(filter_by_country(sample_df, "All")) == len(sample_df)
    assert len(filter_by_country(sample_df, None)) == len(sample_df)
    tr = filter_by_country(sample_df, "Türkiye")
    assert list(tr["id"]) == ["eq1", "eq2", "eq3"]


def test_filter_by_region(sample_df):
    assert len(filter_by_region(sample_df, "All")) == len(sample_df)
    ca = filter_by_region(sample_df, "California")
    assert list(ca["id"]) == ["eq5"]


def test_filter_by_province(sample_df):
    assert len(filter_by_province(sample_df, "All")) == len(sample_df)
    izmir = filter_by_province(sample_df, "Izmir")
    assert list(izmir["id"]) == ["eq1", "eq3"]


def test_filter_by_keyword_case_insensitive_and_safe(sample_df):
    assert len(filter_by_keyword(sample_df, "")) == len(sample_df)
    assert len(filter_by_keyword(sample_df, None)) == len(sample_df)
    assert list(filter_by_keyword(sample_df, "izmir")["id"]) == ["eq1", "eq3"]
    assert list(filter_by_keyword(sample_df, "TOKYO")["id"]) == ["eq4"]
    # Regex metacharacters should be matched literally without raising
    assert filter_by_keyword(sample_df, "[invalid(regex").empty
