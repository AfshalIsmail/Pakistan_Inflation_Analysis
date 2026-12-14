import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

DATE_COL = "Date"

df = pd.read_csv("data/processed/inflation_clean.csv", parse_dates=[DATE_COL])
df = df.sort_values(DATE_COL).reset_index(drop=True)

os.makedirs("visualizations", exist_ok=True)


def make_chart(columns, labels, colors, title, filename):
    fig, ax = plt.subplots(figsize=(9, 5.5))

    for col, label, color in zip(columns, labels, colors):
        ax.plot(df[DATE_COL], df[col], color=color, lw=2,
                marker="o", ms=3, label=label)

    ax.axhline(0, color="black", lw=0.8)

    ax.set_title(title, fontsize=13, fontweight="bold", pad=10)
    ax.set_xlabel("Month")
    ax.set_ylabel("Inflation, YoY (%)")

    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    fig.autofmt_xdate(rotation=30, ha="right")

    ax.grid(True, alpha=0.3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)

    ax.legend(frameon=False, loc="upper left")

    fig.text(0.01, 0.01, "Source: Pakistan Bureau of Statistics",
             fontsize=8, color="gray")
    fig.tight_layout(rect=[0, 0.03, 1, 1])

    fig.savefig(f"visualizations/{filename}", dpi=300)
    print("Saved:", filename)
    return fig


# Chart 1: National vs Urban vs Rural CPI
make_chart(
    columns=["National_YoY", "Urban_YoY", "Rural_YoY"],
    labels=["National", "Urban", "Rural"],
    colors=["#2ca02c", "#1f77b4", "#d62728"],
    title="CPI Inflation: National vs Urban vs Rural (YoY, %)",
    filename="cpi_national_urban_rural.png",
)

# Chart 2: CPI vs SPI vs WPI
make_chart(
    columns=["National_YoY", "SPI_YoY", "WPI_YoY"],
    labels=["CPI (National)", "SPI (Sensitive Prices)", "WPI (Wholesale)"],
    colors=["#2ca02c", "#9467bd", "#8c564b"],
    title="CPI vs SPI vs WPI Inflation (YoY, %)",
    filename="cpi_vs_spi_wpi.png",
)

plt.show()