def export_to_csv(df):
    df = df.reset_index(drop=True)
    csv_data = df.to_csv(index=False, encoding="utf-8-sig")
    return csv_data