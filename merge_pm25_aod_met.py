import pandas as pd

# Load datasets
pm25 = pd.read_csv("processed/final_pm25_aod_2015_jan_apr.csv")
met = pd.read_csv("shared/nasa_power_meteorology_2015.csv")

# Convert dates
pm25["date"] = pd.to_datetime(pm25["date"])
met["date"] = pd.to_datetime(met["date"], format="%Y%m%d")

# Normalize city names
pm25["city"] = pm25["city"].str.lower().str.strip()
met["city"] = met["city"].str.lower().str.strip()

# Merge on city + date
df = pm25.merge(
    met[[
        "date",
        "city",
        "temperature",
        "humidity",
        "wind_speed",
        "precipitation"
    ]],
    on=["city", "date"],
    how="inner"
)

df.to_csv("processed/final_pm25_aod_met_2015.csv", index=False)

print("Merged rows:", len(df))
print(df.head())