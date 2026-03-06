import pandas as pd
import joblib

# Load trained model
model = joblib.load("pm25_2015_model.pkl")
le = joblib.load("city_encoder.pkl")

# Load 2016 feature-only dataset
df = pd.read_csv("final_daily_2016_features.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["city", "date"])

# IMPORTANT:
# For lag features in 2016, we use last days of 2015
df_prev = pd.read_csv("final_daily_2015_dataset.csv")
df_prev["date"] = pd.to_datetime(df_prev["date"])
df_prev = df_prev.sort_values(["city", "date"])

# Take last 3 days of 2015 per city
last_days = df_prev.groupby("city").tail(3)

# Combine for lag continuity
df_combined = pd.concat([last_days, df])

# Create lag features
df_combined["pm25_lag1"] = df_combined.groupby("city")["pm25"].shift(1)
df_combined["pm25_lag2"] = df_combined.groupby("city")["pm25"].shift(2)
df_combined["pm25_lag3"] = df_combined.groupby("city")["pm25"].shift(3)
df_combined["pm25_roll3"] = (
    df_combined.groupby("city")["pm25"]
    .rolling(3).mean().reset_index(0, drop=True)
)

# Keep only 2016 rows
df_2016 = df_combined[df_combined["date"].dt.year == 2016]

# Encode city
df_2016["city_encoded"] = le.transform(df_2016["city"])

features = [
    "mean_aod","t2m","rh2m","ws2m","prectotcorr",
    "pm25_lag1","pm25_lag2","pm25_lag3","pm25_roll3",
    "city_encoded"
]

# Predict
df_2016["pm25_predicted"] = model.predict(df_2016[features])

# Save new CSV
df_2016[["city","date","pm25_predicted"]].to_csv(
    "pm25_daily_2016_predicted.csv",
    index=False
)

print("✅ 2016 prediction CSV created")