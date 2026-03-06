import pandas as pd

files = [
    "processed/aod_india_2015_01.csv",
    "processed/aod_india_2015_02.csv",
    "processed/aod_india_2015_03.csv",
    "processed/aod_india_2015_04.csv",
]

df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
df.to_csv("processed/aod_india_2015_jan_apr.csv", index=False)
print("Total AOD rows:", len(df))