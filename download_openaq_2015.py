import requests
import pandas as pd

CITY = "Delhi"   # 🔁 Change if needed

url = "https://api.openaq.org/v2/measurements"

params = {
    "city": CITY,
    "parameter": "pm25",
    "date_from": "2015-01-01",
    "date_to": "2015-12-31",
    "limit": 10000,
    "page": 1,
    "offset": 0,
    "sort": "asc"
}

response = requests.get(url, params=params)
data = response.json()

results = data.get("results", [])

if not results:
    print("❌ No data found for 2015.")
else:
    df = pd.json_normalize(results)
    df.to_csv("openaq_pm25_2015_raw.csv", index=False)
    print("✅ Data downloaded:", len(df), "rows")