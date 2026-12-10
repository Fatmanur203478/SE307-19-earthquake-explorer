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
