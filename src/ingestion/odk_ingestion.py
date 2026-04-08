import requests
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL")
API_TOKEN = os.getenv("API_TOKEN")

def fetch_odk_data():
    headers = {"Authorization": f"Token {API_TOKEN}"}
    all_data = []
    url = API_URL

    while url:
        res = requests.get(url, headers=headers)
        if res.status_code != 200:
            raise Exception(f"API error: {res.status_code}")
        data = res.json()
        all_data.extend(data["results"])
        url = data.get("next")

    return pd.json_normalize(all_data)