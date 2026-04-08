import pandas as pd
from src.processing.data_cleaning import clean_data

def test_clean_data():
    df = pd.DataFrame({"wait_time": [-5, 10]})
    cleaned = clean_data(df)
    assert cleaned["wait_time"].min() >= 0