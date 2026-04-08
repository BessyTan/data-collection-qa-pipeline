def run_rules(df):
    issues = []

    if df["wait_time"].min() < 0:
        issues.append("Negative wait time detected")

    if df["vote_time"].isnull().sum() > 0:
        issues.append("Missing vote_time values")

    return issues