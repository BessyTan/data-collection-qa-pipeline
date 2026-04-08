import yaml

def load_schema(path="config/schema.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def validate_schema(df, schema):
    errors = []
    for col, dtype in schema.items():
        if col not in df.columns:
            errors.append(f"Missing column: {col}")
    return errors