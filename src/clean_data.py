import pandas as pd

df = pd.read_csv("data/processed/table_1a_inflation.csv")

df["Date"] = pd.to_datetime(
    df["Period"].str[:3] + "-" + df["Period"].str[-2:], format="%b-%y"
)

df = df.sort_values("Date").reset_index(drop=True)

print(df[["Period", "Date", "National_YoY"]].head())
print(df.isna().sum().sum(), "missing values")

df.to_csv("data/processed/inflation_clean.csv", index=False)
