import pandas as pd

# Load monthly satellite data
sat = pd.read_csv("aod_2015_full_monthly.csv")

print("Original columns:", sat.columns.tolist())
print("Rows (monthly):", len(sat))

# Normalize columns
sat.columns = sat.columns.str.strip().str.lower()

# Rename month column to date (if needed)
if "month" in sat.columns:
    sat = sat.rename(columns={"month": "date"})

# Convert to datetime
sat["date"] = pd.to_datetime(sat["date"])

# Sort by date (important for resampling)
sat = sat.sort_values("date")

# Convert MONTHLY → DAILY (forward fill)
sat_daily = (
    sat.set_index("date")
       .resample("D")
       .ffill()
       .reset_index()
)

# Keep only required columns
sat_daily = sat_daily[["date", "mean_aod"]]

# Save daily satellite data
sat_daily.to_csv("satellite_2015_daily.csv", index=False)

print("✅ Satellite MONTHLY → DAILY conversion complete")
print("Rows (daily):", len(sat_daily))
print(sat_daily.head())