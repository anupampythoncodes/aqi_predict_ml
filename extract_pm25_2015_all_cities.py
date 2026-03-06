import pandas as pd

# Load full dataset
df = pd.read_csv("archive/city_day.csv")

# Convert Date to datetime
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Filter only year 2015
df_2015 = df[df["Date"].dt.year == 2015]

print("Total 2015 rows (all pollutants):", len(df_2015))

# Keep only valid PM2.5 rows
df_pm25_2015 = df_2015[df_2015["PM2.5"].notna()]

print("Total valid PM2.5 rows in 2015:", len(df_pm25_2015))

# Keep only required columns
df_pm25_2015 = df_pm25_2015[["City", "Date", "PM2.5"]]

# Save
df_pm25_2015.to_csv("pm25_all_cities_2015_daily.csv", index=False)

print("✅ File created: pm25_all_cities_2015_daily.csv")

# Show date range
print("Min date:", df_pm25_2015["Date"].min())
print("Max date:", df_pm25_2015["Date"].max())

# Show number of cities
print("Number of cities:", df_pm25_2015["City"].nunique())