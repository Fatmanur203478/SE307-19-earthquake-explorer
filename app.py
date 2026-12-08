
from data_loader import load_earthquake_data
from filters import (
    filter_by_magnitude_range,
    filter_by_depth,
    filter_by_date
)
from earthquake_stats import (
    get_total_earthquakes,
    get_average_magnitude,
    get_max_magnitude,
    get_average_depth,
    get_max_depth
)
from export import export_to_csv


# Load earthquake data
df = load_earthquake_data()

print("Total earthquakes:", get_total_earthquakes(df))


# Test filters
filtered_df = filter_by_magnitude_range(df, 4, 6)
filtered_df = filter_by_depth(filtered_df, 0, 70)
filtered_df = filter_by_date(
    filtered_df,
    "2026-06-01",
    "2026-08-31"
)

print("Filtered earthquakes:", len(filtered_df))


# Test statistics
print("Average magnitude:", get_average_magnitude(filtered_df))
print("Maximum magnitude:", get_max_magnitude(filtered_df))
print("Average depth:", get_average_depth(filtered_df))
print("Maximum depth:", get_max_depth(filtered_df))


# Test CSV export
csv_data = export_to_csv(filtered_df)

with open("earthquakes_filtered.csv", "w", encoding="utf-8-sig", newline="") as file:
    file.write(csv_data)

print("CSV file exported successfully.")
