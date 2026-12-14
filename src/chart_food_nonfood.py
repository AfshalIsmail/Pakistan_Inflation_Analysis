import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

DATE_COL = "Date"
FOOD_COL = "Food_Urban_YoY"
NONFOOD_COL = "NonFood_Urban_YoY"

df = pd.read_csv("data/processed/inflation_clean.csv", parse_dates=[DATE_COL])
df = df.sort_values(DATE_COL).reset_index(drop=True)

fig, ax = plt.subplots(figsize=(9, 5.5))

# Lines
ax.plot(df[DATE_COL], df[FOOD_COL], color="#1f77b4", lw=2,
        marker="o", ms=3, label="Food (Urban)")
ax.plot(df[DATE_COL], df[NONFOOD_COL], color="#ff7f0e", lw=2,
        marker="o", ms=3, label="Non-Food (Urban)")

# Zero line
ax.axhline(0, color="black", lw=0.8)

# Annotate the peak of each series (label placed above the point)
for col, color in [(FOOD_COL, "#1f77b4"), (NONFOOD_COL, "#ff7f0e")]:
    i = df[col].idxmax()
    ax.annotate(
        f"{df.loc[i, col]:.1f}%",
        xy=(df.loc[i, DATE_COL], df.loc[i, col]),
        xytext=(0, 12), textcoords="offset points",
        ha="center", color=color, fontweight="bold",
    )

# Headroom so the top label isn't squeezed against the border
top = df[[FOOD_COL, NONFOOD_COL]].max().max()
ax.set_ylim(top=top + 2)

# Labels and title
ax.set_title("Urban Food vs Non-Food Inflation (YoY, %)",
             fontsize=13, fontweight="bold", pad=10)
ax.set_xlabel("Month")
ax.set_ylabel("Inflation, YoY (%)")

# Date axis
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
fig.autofmt_xdate(rotation=30, ha="right")

# Grid and borders
ax.grid(True, alpha=0.3)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

ax.legend(frameon=False, loc="upper left")

# Source note
fig.text(0.01, 0.01, "Source: Pakistan Bureau of Statistics",
         fontsize=8, color="gray")

fig.tight_layout(rect=[0, 0.03, 1, 1])

# Save a high-resolution copy
os.makedirs("visualizations", exist_ok=True)
fig.savefig("visualizations/food_vs_nonfood_inflation.png", dpi=300)

plt.show()