import pandas as pd

df = pd.read_csv("marketing_campaign.csv")

print(df.head())

print(df.info())

print(df.describe())

print(df.columns)
