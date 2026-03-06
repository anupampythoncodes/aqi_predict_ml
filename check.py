import pandas as pd

print("AOD rows:", len(pd.read_csv("aod_2015_full_monthly.csv")))
print("MET rows:", len(pd.read_csv("met_2015_monthly.csv")))
print("PM2.5 rows:", len(pd.read_csv("pm25_2015_monthly.csv")))