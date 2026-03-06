import pandas as pd
import numpy as np

from sklearn.model_selection import KFold, cross_val_score
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

# =========================
# Load merged daily dataset
# =========================
df = pd.read_csv("final_daily_2015_dataset.csv")

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Sort properly (IMPORTANT)
df = df.sort_values(["city", "date"])

# =========================
# 🔥 CREATE LAG FEATURES
# =========================
df["pm25_lag1"] = df.groupby("city")["pm25"].shift(1)
df["pm25_lag2"] = df.groupby("city")["pm25"].shift(2)
df["pm25_lag3"] = df.groupby("city")["pm25"].shift(3)

# 🔥 Rolling mean (VERY POWERFUL)
df["pm25_roll3"] = (
    df.groupby("city")["pm25"]
      .rolling(3)
      .mean()
      .reset_index(0, drop=True)
)

# Drop NaN rows created by lagging
df = df.dropna()

print("Training samples after lagging:", len(df))

# =========================
# Encode city
# =========================
le = LabelEncoder()
df["city_encoded"] = le.fit_transform(df["city"])

# =========================
# Feature selection
# =========================
X = df[
    [
        "mean_aod",
        "t2m",
        "rh2m",
        "ws2m",
        "prectotcorr",
        "pm25_lag1",
        "pm25_lag2",
        "pm25_lag3",
        "pm25_roll3",
        "city_encoded"
    ]
]

y = df["pm25"]

# =========================
# K-Fold CV
# =========================
kf = KFold(n_splits=5, shuffle=True, random_state=42)

models = {
    "Decision Tree": DecisionTreeRegressor(
        max_depth=20,
        random_state=42
    ),
    "Random Forest": RandomForestRegressor(
        n_estimators=400,
        max_depth=25,
        random_state=42,
        n_jobs=-1
    ),
    "XGBoost": XGBRegressor(
        n_estimators=400,
        learning_rate=0.05,
        max_depth=6,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )
}

results = []

for name, model in models.items():
    mae = -cross_val_score(
        model,
        X,
        y,
        cv=kf,
        scoring="neg_mean_absolute_error"
    ).mean()

    accuracy = 100 - (mae / y.mean() * 100)
    results.append([name, mae, accuracy])

results_df = pd.DataFrame(
    results,
    columns=["Model", "MAE", "Accuracy (%)"]
)

print("\n🔥 DAILY MODEL WITH LAG FEATURES 🔥\n")
print(results_df.sort_values("MAE").round(2))