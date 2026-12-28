
import requests
import pandas as pd
from pathlib import Path

API_URL = "https://disease.sh/v3/covid-19/countries?sort=cases"
DATA_FOLDER = Path(__file__).parent / "DATA"
DATA_FOLDER.mkdir(exist_ok=True)
response = requests.get(API_URL, timeout=30)
response.raise_for_status()

data = response.json()

df = pd.json_normalize(data)
csv_path = DATA_FOLDER / "raw.csv"
df.to_csv(csv_path, index=False)

print("COVID-19 data downloaded successfully!")
print("Number of countries:", len(df))
print("Saved to:", csv_path)

print("\nFirst five records:")
print(df.head())
