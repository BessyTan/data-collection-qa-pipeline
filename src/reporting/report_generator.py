import json

def generate_report(results, path="data/processed/report.json"):
    with open(path, "w") as f:
        json.dump(results, f, indent=4)