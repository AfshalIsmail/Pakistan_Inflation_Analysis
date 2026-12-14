import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/inflation_clean.csv", parse_dates=["Date"])

plt.figure(figsize=(10, 5))
plt.plot(df["Date"], df["National_YoY"], marker="o", label="National CPI")
plt.plot(df["Date"], df["Urban_YoY"], label="Urban CPI")
plt.plot(df["Date"], df["Rural_YoY"], label="Rural CPI")
plt.title("Pakistan CPI Inflation, Year-on-Year (%)")
plt.xlabel("Month")
plt.ylabel("Inflation (%)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("visualizations/cpi_yoy_trend.png", dpi=150)
plt.show()