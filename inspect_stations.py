import pandas as pd

df = pd.read_csv("archive/stations.csv")
print(df.columns)
print(df.head())