import pandas as pd

PM25_FILE = "pm25_all_cities_2015_daily.csv"

# Load
df = pd.read_csv(PM25_FILE)

print("Original Columns:", df.columns.tolist())
print("Rows before aggregation:", len(df))

# 🔑 Normalize column names
df.columns = (
    df.columns
      .str.strip()
      .str.lower()
      .str.replace(".", "", regex=False)
)

print("Normalized Columns:", df.columns.tolist())

# Now these ALWAYS exist
# city | date | pm25

# Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Drop invalid rows
df = df.dropna(subset=["date", "pm25"])

# Create year-month
df["year_month"] = df["date"].dt.to_period("M")

# Monthly mean
monthly_pm25 = (
    df.groupby("year_month", as_index=False)
      .agg(pm25_mean=("pm25", "mean"))
)

# Convert to timestamp
monthly_pm25["year_month"] = monthly_pm25["year_month"].dt.to_timestamp()

# Save
monthly_pm25.to_csv("pm25_2015_monthly.csv", index=False)

print("✅ PM2.5 monthly aggregation complete")
print("Rows after aggregation:", len(monthly_pm25))
print(monthly_pm25)