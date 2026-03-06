import pandas as pd

# Load datasets
pm25 = pd.read_csv("pm25_daily_2015.csv")
sat = pd.read_csv("satellite_2015_daily.csv")
meteo = pd.read_csv("meteo_2015_daily.csv")

# Convert date columns
pm25["date"] = pd.to_datetime(pm25["date"])
sat["date"] = pd.to_datetime(sat["date"])
meteo["date"] = pd.to_datetime(meteo["date"])

print("PM2.5 rows:", len(pm25))
print("Satellite rows:", len(sat))
print("Meteo rows:", len(meteo))

# Merge PM2.5 + Satellite
merged = pm25.merge(sat, on="date", how="inner")

# Merge with Meteorology
merged = merged.merge(meteo, on="date", how="inner")

# Sort
merged = merged.sort_values(["city", "date"])

# Save final dataset
merged.to_csv("final_daily_2015_dataset.csv", index=False)

print("\n✅ FINAL DAILY DATASET CREATED")
print("Final rows:", len(merged))
print("Columns:", merged.columns.tolist())
print(merged.head())