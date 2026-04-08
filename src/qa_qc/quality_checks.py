from src.validation.schema_validator import validate_schema
from src.validation.rules_engine import run_rules

def run_quality_checks(df, schema):
    return {
        "schema_errors": validate_schema(df, schema),
        "rule_issues": run_rules(df)
    }