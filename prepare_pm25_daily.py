import pandas as pd

# Load raw city-wise daily data
df = pd.read_csv("archive/city_day.csv")

print("Original columns:")
print(df.columns.tolist())
print("Total rows:", len(df))

# Normalize column names
df.columns = df.columns.str.strip().str.lower()

# Rename for consistency
df = df.rename(columns={
    "pm2.5": "pm25",
    "date": "date",
    "city": "city"
})

# Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Filter only year 2015
df_2015 = df[df["date"].dt.year == 2015]

# Keep only required columns
df_2015 = df_2015[["city", "date", "pm25"]]

# Drop missing PM2.5 values
df_2015 = df_2015.dropna(subset=["pm25"])

# Sort for cleanliness
df_2015 = df_2015.sort_values(["city", "date"])

# Save output
df_2015.to_csv("pm25_daily_2015.csv", index=False)

print("✅ PM2.5 DAILY 2015 DATASET CREATED")
print("Rows:", len(df_2015))
print(df_2015.head())