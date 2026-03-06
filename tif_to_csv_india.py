import rasterio
import pandas as pd

TIF_PATH = "processed/aod_2015_04.tif"
OUT_CSV  = "processed/aod_india_2015_04.csv"
# change month string to "2015-02"

# India bounding box
LAT_MIN, LAT_MAX = 6, 37
LON_MIN, LON_MAX = 68, 97

rows = []

with rasterio.open(TIF_PATH) as src:
    data = src.read(1)
    transform = src.transform

    height, width = data.shape

    for row in range(height):
        for col in range(width):
            value = data[row, col]

            # Ignore fill values
            if value > -900:
                lon, lat = transform * (col, row)

                if LAT_MIN <= lat <= LAT_MAX and LON_MIN <= lon <= LON_MAX:
                    rows.append([
                        lat,
                        lon,
                        float(value),
                        "2015-01"
                    ])

# Create DataFrame
df = pd.DataFrame(rows, columns=["lat", "lon", "AOD", "month"])

# Save CSV
df.to_csv(OUT_CSV, index=False)

print("✅ CSV saved:", OUT_CSV)
print("📊 Total rows:", len(df))