
from filters import filter_by_date


def get_period_summary(df, start_date, end_date):

    if start_date > end_date:
        raise ValueError(
            "Start date cannot be after end date."
        )

    period_df = filter_by_date(
        df,
        start_date,
        end_date
    )

    total = len(period_df)

    days = (end_date - start_date).days + 1

    daily_average = total / days

    if period_df.empty:
        return {
            "total": 0,
            "daily_average": 0.0,
            "average_magnitude": None,
            "max_magnitude": None,
            "average_depth": None
        }

    return {
        "total": total,
        "daily_average": daily_average,
        "average_magnitude": period_df["mag"].mean(),
        "max_magnitude": period_df["mag"].max(),
        "average_depth": period_df["depth"].mean()
    }

def compare_periods(
    df,
    start_a, end_a,
    start_b, end_b
):

    period_a = get_period_summary(
        df, start_a, end_a
    )

    period_b = get_period_summary(
        df, start_b, end_b
    )

    difference = (
        period_b["total"] - period_a["total"]
    )

    daily_difference = (
        period_b["daily_average"]
        - period_a["daily_average"]
    )

    return {
        "period_a": period_a,
        "period_b": period_b,
        "total_difference": difference,
        "daily_average_difference": daily_difference
    }

def get_country_summary(df, country):
    country_df = df[df["country"] == country]

    magnitudes = country_df["mag"].dropna()
    depths = country_df["depth"].dropna()

    return {
        "country": country,
        "total": int(len(country_df)),

        "average_magnitude": (
            round(float(magnitudes.mean()), 2)
            if not magnitudes.empty else None
        ),

        "max_magnitude": (
            round(float(magnitudes.max()), 1)
            if not magnitudes.empty else None
        ),

        "average_depth": (
            round(float(depths.mean()), 2)
            if not depths.empty else None
        )
    }
