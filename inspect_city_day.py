import pandas as pd

df = pd.read_csv("archive/city_day.csv")

print(df.columns)
print(df.head())
print("Date range:", df['Date'].min(), "to", df['Date'].max())