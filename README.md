# Pakistan Inflation (CPI) Analysis

Analysis of Pakistan's year-on-year inflation from February 2025 to November 2026, built from the Pakistan Bureau of Statistics (PBS) Monthly Review (Nov 2026). The project covers data extraction, cleaning, charts, written findings and an interactive Streamlit dashboard.

## What this project does

- Extracts Table 1.a from the PBS Monthly Review PDF into a CSV using `pdfplumber`
- Cleans the data (22 months of national, urban, rural, food, non-food, SPI and WPI inflation)
- Creates charts with `pandas` and `matplotlib`
- Presents the results in an interactive Streamlit dashboard

## Key findings

- Non-food urban inflation peaked at about 15.2% in mid-2026, above the food peak of about 12.1%.
- National CPI rose from about 0.3% in Apr 2025 to a peak of about 11.7% in May 2026, and ended at about 9.7% in Nov 2026.
- Wholesale inflation (WPI) was near zero for most of 2025, then jumped to about 13.6% in Apr 2026 and stayed high, around 13% in Nov 2026.
- Rural inflation ended 2026 slightly higher than urban (about 10.4% vs 9.3%).

Full findings are in [reports/findings.md](reports/findings.md). Figures are read from the charts, so they are approximate.

## Charts

![Food vs Non-Food](visualizations/food_vs_nonfood.png)
![National vs Urban vs Rural](visualizations/cpi_national_urban_rural.png)
![CPI vs SPI vs WPI](visualizations/cpi_vs_spi_wpi.png)

## Project structure

```
Pakistan_Inflation_Analysis/
├── data/
│   ├── raw/
│   └── processed/inflation_clean.csv
├── src/
│   ├── app.py                  # Streamlit dashboard
│   ├── chart_food_nonfood.py
│   └── chart_more.py
├── reports/findings.md
├── visualizations/
└── requirements.txt
```

## How to run

1. Install the requirements:

   ```
   pip install -r requirements.txt
   ```

2. Run the dashboard:

   ```
   python -m streamlit run src/app.py
   ```

## Data source

Pakistan Bureau of Statistics, Monthly Review on Price Indices, November 2026.

## Tools

Python, pandas, matplotlib, Streamlit, pdfplumber, Git, GitHub, VS Code.

## Author

Afshal Ismail, Statistics student, University of Malakand.
