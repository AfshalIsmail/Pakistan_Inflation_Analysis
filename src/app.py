from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pakistan Inflation Dashboard", layout="wide")

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "processed" / "inflation_clean.csv"

SERIES = {
    "National CPI": "National_YoY",
    "Urban CPI": "Urban_YoY",
    "Rural CPI": "Rural_YoY",
    "Food (Urban)": "Food_Urban_YoY",
    "Food (Rural)": "Food_Rural_YoY",
    "Non-Food (Urban)": "NonFood_Urban_YoY",
    "Non-Food (Rural)": "NonFood_Rural_YoY",
    "SPI (Sensitive Prices)": "SPI_YoY",
    "WPI (Wholesale)": "WPI_YoY",
}


@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE, parse_dates=["Date"])
    return df.sort_values("Date").reset_index(drop=True)


df = load_data()

st.title("Pakistan Inflation Dashboard")
st.caption("Year-on-year inflation (%), Feb 2025 to Nov 2026. Source: Pakistan Bureau of Statistics")

chosen = st.multiselect(
    "Choose series to compare",
    options=list(SERIES.keys()),
    default=["National CPI", "WPI (Wholesale)"],
)

if not chosen:
    st.info("Select at least one series above.")
else:
    fig, ax = plt.subplots(figsize=(10, 5))
    for name in chosen:
        ax.plot(df["Date"], df[SERIES[name]], lw=2, marker="o", ms=3, label=name)

    ax.axhline(0, color="black", lw=0.8)
    ax.set_ylabel("Inflation, YoY (%)")
    ax.set_xlabel("Month")
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    fig.autofmt_xdate(rotation=30, ha="right")
    ax.grid(True, alpha=0.3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    st.pyplot(fig)

    st.subheader("Latest and peak values")
    cols = st.columns(len(chosen))
    for col, name in zip(cols, chosen):
        series = df[SERIES[name]]
        peak_row = df.loc[series.idxmax()]
        col.metric(
            label=name,
            value=f"{series.iloc[-1]:.1f}%",
            delta=f"peak {series.max():.1f}% ({peak_row['Date']:%b %Y})",
            delta_color="off",
        )

with st.expander("Show data table"):
    st.dataframe(df)