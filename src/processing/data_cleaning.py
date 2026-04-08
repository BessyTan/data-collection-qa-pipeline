def clean_data(df):
    df = df.copy()
    df.columns = df.columns.str.lower().str.strip()
    df = df.drop_duplicates()
    df["wait_time"] = df["wait_time"].clip(lower=0)
    df = df.fillna({"vote_time": "UNKNOWN"})
    return df