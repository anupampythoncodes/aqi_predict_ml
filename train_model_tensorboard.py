import pandas as pd
import numpy as np
import os

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor
from sklearn.linear_model import Ridge
from xgboost import XGBRegressor

from torch.utils.tensorboard import SummaryWriter

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("processed/final_pm25_aod_met_2015.csv")

df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.month
df["pm25_log"] = np.log1p(df["pm25"])

X = df[
    [
        "AOD",
        "latitude",
        "longitude",
        "month",
        "temperature",
        "humidity",
        "wind_speed",
        "precipitation",
        "city",
    ]
]

y = df["pm25_log"]

# =========================
# PREPROCESSING
# =========================
categorical = ["city"]
numeric = [
    "AOD",
    "latitude",
    "longitude",
    "month",
    "temperature",
    "humidity",
    "wind_speed",
    "precipitation",
]

preprocessor = ColumnTransformer(
    [
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
        ("num", "passthrough", numeric),
    ]
)

# =========================
# TRAIN / TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# =========================
# MODELS
# =========================
models = {
    "Ridge": Ridge(alpha=2.0),

    "RandomForest": RandomForestRegressor(
        n_estimators=500,
        random_state=42,
        n_jobs=-1
    ),

    "ExtraTrees": ExtraTreesRegressor(
        n_estimators=600,
        random_state=42,
        n_jobs=-1
    ),

    "XGBoost": XGBRegressor(
        n_estimators=800,
        learning_rate=0.03,
        max_depth=6,
        subsample=0.8,
        colsample_bytree=0.8,
        objective="reg:squarederror",
        random_state=42,
        n_jobs=-1
    )
}

# =========================
# TENSORBOARD LOGGING
# =========================
log_dir = "runs/pm25_model_comparison"
os.makedirs(log_dir, exist_ok=True)

writer = SummaryWriter(log_dir=log_dir)

# =========================
# TRAIN & LOG (LINE CHART)
# =========================
model_step = 0

for model_name, model in models.items():

    print(f"\nTraining {model_name}...")

    pipeline = Pipeline(
        [
            ("prep", preprocessor),
            ("model", model),
        ]
    )

    pipeline.fit(X_train, y_train)

    y_pred_log = pipeline.predict(X_test)

    # inverse log
    y_pred = np.expm1(y_pred_log)
    y_true = np.expm1(y_test)

    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)
    accuracy = max(0, r2) * 100

    print(f"{model_name} → R²: {round(r2,3)}, Accuracy: {round(accuracy,2)}%")

    # 🔥 LINE CHART SCALARS (SAME TAG, DIFFERENT STEPS)
    writer.add_scalar("Accuracy_Comparison", accuracy, model_step)
    writer.add_scalar("R2_Comparison", r2, model_step)

    # Optional: per-model metrics
    writer.add_scalar(f"{model_name}/Accuracy", accuracy, 0)
    writer.add_scalar(f"{model_name}/MAE", mae, 0)
    writer.add_scalar(f"{model_name}/RMSE", rmse, 0)

    model_step += 1

writer.close()

print("\n✅ Training complete. TensorBoard line charts written.")