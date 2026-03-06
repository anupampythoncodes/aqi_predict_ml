import pandas as pd

MET_FILE = "shared/metereo.csv"

# NASA POWER CSV has a text header → skip first 12 lines
df = pd.read_csv(MET_FILE, skiprows=12)

print("Rows before aggregation:", len(df))
print("Columns:", df.columns)

# Convert YEAR + DOY to proper date
df["date"] = pd.to_datetime(df["YEAR"].astype(str), format="%Y") + \
             pd.to_timedelta(df["DOY"] - 1, unit="D")

# Create month column
df["month"] = df["date"].dt.to_period("M")

# Monthly mean
monthly_met = (
    df.groupby("month")[["T2M", "RH2M", "WS2M", "PRECTOTCORR"]]
      .mean()
      .reset_index()
)

monthly_met["month"] = monthly_met["month"].dt.to_timestamp()

monthly_met.to_csv("met_2015_monthly.csv", index=False)

print("✅ Meteorology monthly aggregation complete")
print(monthly_met)