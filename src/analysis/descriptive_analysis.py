def summarize(df):
    return {
        "rows": len(df),
        "missing": df.isnull().sum().to_dict(),
        "avg_wait_time": df["wait_time"].mean()
    }