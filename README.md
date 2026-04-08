#  Data Collection & QA/QC Pipeline with Monitoring Dashboard

##  Overview
This project implements a **data collection, validation, and quality assurance (QA/QC) pipeline** designed to simulate real-world **survey and observation data workflows** (e.g., election monitoring, field data collection).

It includes:
- API-based data ingestion (ODK/KoboToolbox-ready)
- Automated QA/QC validation (schema + rule-based checks)
- Data cleaning and anomaly detection
- Real-time monitoring dashboard using Streamlit
- Reporting for monitoring & evaluation (M&E)

---

##  Live Demo


---

##  Features

###  Data Collection
- Supports CSV upload or API ingestion (ODK-style)
- Handles structured and semi-structured datasets

###  Quality Assurance (QA/QC)
- Schema validation
- Rule-based validation (missing values, invalid entries)
- Automated anomaly detection (outliers)

###  Data Processing
- Data cleaning and normalization
- Duplicate removal
- Missing value handling

###  Monitoring Dashboard
- Interactive Streamlit UI
- Real-time summaries and metrics
- Visualizations for non-technical users

###  Reporting
- JSON-based reports
- Summary statistics for decision-making

---

##  Use Case
This project simulates **field data collection workflows**, such as:
- Election observation data
- Survey data collection
- Monitoring & evaluation (M&E) systems

---

##  Project Structure
data-collection-qa-pipeline/
│
├── config/ # Schema definitions
├── data/ # Raw and processed data
├── src/ # Pipeline modules
│ ├── ingestion/ # API ingestion (ODK)
│ ├── validation/ # QA/QC checks
│ ├── processing/ # Data cleaning
│ ├── qa_qc/ # Quality control orchestration
│ ├── analysis/ # Summary statistics
│ ├── reporting/ # Report generation
│ └── utils/ # Logging/utilities
│
├── app.py # Streamlit dashboard
├── main.py # Pipeline runner
└── requirements.txt


---

##  How to Run

### 1. Clone repo

git clone https://github.com/BessyTan/data-collection-qa-pipeline.git

cd data-collection-qa-pipeline


### 2. Install dependencies

pip install -r requirements.txt


### 3. Run pipeline

python main.py


### 4. Launch dashboard

streamlit run app.py


---

##  ODK / API Integration (Optional)

1. Add credentials to `.env`:

API_URL=your_api_url
API_TOKEN=your_token


2. Enable API ingestion in `app.py`

---

##  Sample Data

The project includes a sample dataset simulating observation data:
- Missing values
- Invalid entries
- Outliers

Used to demonstrate QA/QC workflows.

---

##  Testing

pytest tests/


---

## Key Skills Demonstrated

- Data collection workflows
- QA/QC (validation, anomaly detection)
- Data cleaning & transformation
- API integration
- Data visualization & reporting
- Monitoring & evaluation systems

---

##  Future Improvements

- Streamlit real-time refresh
- Airflow pipeline orchestration
- Advanced visualizations (Plotly)
- Role-based dashboards

