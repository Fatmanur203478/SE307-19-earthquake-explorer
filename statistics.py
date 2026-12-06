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