import pandas as pd

df = pd.read_csv("data/processed/inflation_clean.csv", parse_dates=["Date"])

# 1. Highest and lowest National inflation (YoY)
top = df.loc[df["National_YoY"].idxmax()]
low = df.loc[df["National_YoY"].idxmin()]
print("Highest National YoY:", top["Period"], top["National_YoY"])
print("Lowest National YoY:", low["Period"], low["National_YoY"])

# 2. Average and spread
print("Average National YoY:", round(df["National_YoY"].mean(), 2))
print("Standard deviation:", round(df["National_YoY"].std(), 2))

# 3. Urban vs Rural: average gap (Rural minus Urban)
gap = df["Rural_YoY"] - df["Urban_YoY"]
print("Average Rural - Urban gap:", round(gap.mean(), 2))
print("Months Rural was higher:", (gap > 0).sum(), "out of", len(gap))

# 4. Food vs Non-Food (Urban)
print("Average Food Urban YoY:", round(df["Food_Urban_YoY"].mean(), 2))
print("Average NonFood Urban YoY:", round(df["NonFood_Urban_YoY"].mean(), 2))
