from location_parser import parse_location, add_location_columns


def test_parse_location_normalizes_countries():
    assert parse_location("10 km W of Izmir, Turkey") == ("Türkiye", None)
    assert parse_location("20 km S of Tijuana, MX") == ("Mexico", None)
    assert parse_location("15 km E of Yangon, Burma (Myanmar)") == ("Myanmar", None)


def test_parse_location_us_states_and_territories():
    assert parse_location("5 km S of Los Angeles, CA") == ("United States", "California")
    assert parse_location("12 km N of Anchorage, Alaska") == ("United States", "Alaska")
    assert parse_location("8 km SW of San Juan, Puerto Rico") == ("United States", "Puerto Rico")


def test_parse_location_regions_and_unknown():
    assert parse_location("Japan region") == ("Japan", "Japan region")
    assert parse_location("Turkey region") == ("Türkiye", "Turkey region")
    assert parse_location("Mid-Indian Ridge") == (None, "Mid-Indian Ridge")
    assert parse_location(None) == (None, None)
    assert parse_location("   ") == (None, None)


def test_add_location_columns(sample_df):
    raw = sample_df[["id", "place"]].copy()
    enriched = add_location_columns(raw)
    assert "country" in enriched.columns
    assert "region" in enriched.columns
    assert enriched.loc[0, "country"] == "Türkiye"
    assert enriched.loc[4, "country"] == "United States"
    assert enriched.loc[4, "region"] == "California"
