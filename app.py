import streamlit as st
import pandas as pd

from src.processing.data_cleaning import clean_data
from src.qa_qc.quality_checks import run_quality_checks
from src.analysis.descriptive_analysis import summarize
from src.validation.schema_validator import load_schema
from src.validation.anomaly_detection import detect_outliers

st.set_page_config(page_title="Data QA/QC Dashboard", layout="wide")

st.title(" Data Collection & QA/QC Monitoring Dashboard")

# Upload or use sample data
st.sidebar.header("Data Source")

use_sample = st.sidebar.checkbox("Use Sample Data", value=True)

if use_sample:
    df = pd.read_csv("data/raw/sample_data.csv")
else:
    uploaded_file = st.sidebar.file_uploader("Upload CSV")
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
    else:
        st.warning("Please upload a file")
        st.stop()

# Show raw data
st.subheader(" Raw Data")
st.dataframe(df)

# Clean data
df_clean = clean_data(df)

# Load schema
schema = load_schema()

# Run QA/QC
qc_results = run_quality_checks(df_clean, schema)

# Summary
summary = summarize(df_clean)

# Layout
col1, col2 = st.columns(2)

with col1:
    st.subheader(" Quality Checks")

    if qc_results["schema_errors"]:
        st.error(qc_results["schema_errors"])
    else:
        st.success("Schema validation passed")

    if qc_results["rule_issues"]:
        st.warning(qc_results["rule_issues"])
    else:
        st.success("No rule issues detected")

with col2:
    st.subheader(" Summary")
    st.json(summary)

# Anomaly Detection
st.subheader(" Anomaly Detection (Wait Time)")
outliers = detect_outliers(df_clean, "wait_time")

if not outliers.empty:
    st.error("Outliers detected")
    st.dataframe(outliers)
else:
    st.success("No anomalies detected")

# Visualization
st.subheader(" Wait Time Distribution")
st.bar_chart(df_clean["wait_time"])

# Download cleaned data
st.subheader(" Download Cleaned Data")
csv = df_clean.to_csv(index=False)
st.download_button("Download CSV", csv, "cleaned_data.csv", "text/csv")