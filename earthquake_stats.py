import pandas as pd


def get_total_earthquakes(df):
    total = len(df)

    return total

def get_average_magnitude(df):
    average = df["mag"].mean()

    return average

def get_max_magnitude(df):
    maximum = df["mag"].max()

    return maximum

def get_average_depth(df):
    average = df["depth"].mean()

    return average

def get_max_depth(df):
    maximum = df["depth"].max()

    return maximum

def get_median_depth(df):
    median = df["depth"].median()

    return median

def get_magnitude_5_plus_count(df):
    count = (df["mag"] >= 5.0).sum()

    return int(count)

def get_magnitude_6_plus_count(df):
    count = (df["mag"] >= 6.0).sum()

    return int(count)

def get_magnitude_7_plus_count(df):
    count = (df["mag"] >= 7.0).sum()

    return int(count)

def get_top_10_largest_earthquakes(df):
    top_10 = df.nlargest(10, "mag")

    return top_10

def get_magnitude_category_counts(df):
    categories = {
        "Below 2.5": (df["mag"] < 2.5).sum(),
        "2.5–3.9": ((df["mag"] >= 2.5) & (df["mag"] < 4.0)).sum(),
        "4.0–4.9": ((df["mag"] >= 4.0) & (df["mag"] < 5.0)).sum(),
        "5.0–5.9": ((df["mag"] >= 5.0) & (df["mag"] < 6.0)).sum(),
        "6.0–6.9": ((df["mag"] >= 6.0) & (df["mag"] < 7.0)).sum(),
        "7.0+": (df["mag"] >= 7.0).sum()
    }

    return {category: int(count) for category, count in categories.items()}


def get_depth_category_counts(df):
    """Count earthquakes by standard USGS-style depth classifications."""
    if df.empty or "depth" not in df.columns:
        return {
            "Shallow (<70 km)": 0,
            "Intermediate (70–300 km)": 0,
            "Deep (300+ km)": 0,
            "Unclassified (<0 / N/A)": 0,
        }

    depths = df["depth"]
    shallow = ((depths >= 0) & (depths < 70)).sum()
    intermediate = ((depths >= 70) & (depths < 300)).sum()
    deep = (depths >= 300).sum()
    unclassified = len(df) - shallow - intermediate - deep

    return {
        "Shallow (<70 km)": int(shallow),
        "Intermediate (70–300 km)": int(intermediate),
        "Deep (300+ km)": int(deep),
        "Unclassified (<0 / N/A)": int(unclassified),
    }


def get_turkey_province_summary(df):
    """Aggregate earthquake counts and statistics per matched Turkish province."""
    columns = [
        "province",
        "total_earthquakes",
        "average_magnitude",
        "max_magnitude",
        "average_depth",
    ]
    if df.empty or "province" not in df.columns:
        return pd.DataFrame(columns=columns)

    turkey_df = df.dropna(subset=["province"])
    if turkey_df.empty:
        return pd.DataFrame(columns=columns)

    summary = (
        turkey_df.groupby("province", as_index=False)
        .agg(
            total_earthquakes=("mag", "size"),
            average_magnitude=("mag", "mean"),
            max_magnitude=("mag", "max"),
            average_depth=("depth", "mean"),
        )
    )

    summary["average_magnitude"] = summary["average_magnitude"].round(2)
    summary["max_magnitude"] = summary["max_magnitude"].round(1)
    summary["average_depth"] = summary["average_depth"].round(2)

    summary = summary.sort_values(
        by=["total_earthquakes", "max_magnitude", "province"],
        ascending=[False, False, True],
    ).reset_index(drop=True)

    return summary

