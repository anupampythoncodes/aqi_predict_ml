import pandas as pd

df = pd.read_csv("shared/pm25_india_city_daily.csv")
print(df.columns)
print(df.head())