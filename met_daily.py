import pandas as pd

# Load monthly meteorological data
meteo = pd.read_csv("met_2015_monthly.csv")  # change name if needed

print("Original columns:", meteo.columns.tolist())
print("Rows (monthly):", len(meteo))

# Normalize column names
meteo.columns = meteo.columns.str.strip().str.lower()

# Rename month column to date
if "month" in meteo.columns:
    meteo = meteo.rename(columns={"month": "date"})

# Convert to datetime
meteo["date"] = pd.to_datetime(meteo["date"])

# Sort before resampling
meteo = meteo.sort_values("date")

# MONTHLY → DAILY (forward fill)
meteo_daily = (
    meteo.set_index("date")
         .resample("D")
         .ffill()
         .reset_index()
)

# Keep only required columns
meteo_daily = meteo_daily[
    ["date", "t2m", "rh2m", "ws2m", "prectotcorr"]
]

# Save daily meteorology
meteo_daily.to_csv("meteo_2015_daily.csv", index=False)

print("✅ Meteorology MONTHLY → DAILY conversion complete")
print("Rows (daily):", len(meteo_daily))
print(meteo_daily.head())