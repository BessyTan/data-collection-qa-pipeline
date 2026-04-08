import pandas as pd
from src.processing.data_cleaning import clean_data
from src.qa_qc.quality_checks import run_quality_checks
from src.analysis.descriptive_analysis import summarize
from src.reporting.report_generator import generate_report
from src.validation.schema_validator import load_schema

def run_pipeline():
    # Load sample data (replace with ODK ingestion if needed)
    df = pd.read_csv("data/raw/sample_data.csv")

    df_clean = clean_data(df)
    schema = load_schema()

    qc = run_quality_checks(df_clean, schema)
    summary = summarize(df_clean)

    results = {
        "quality_checks": qc,
        "summary": summary
    }

    generate_report(results)

    print("QC:", qc)
    print("Summary:", summary)

if __name__ == "__main__":
    run_pipeline()