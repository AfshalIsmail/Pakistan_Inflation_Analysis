import re
import pdfplumber
import pandas as pd

PDF = "data/raw/Monthly-Review-November2026.pdf"

series = ["National", "Urban", "Rural", "Food_Urban", "Food_Rural",
          "NonFood_Urban", "NonFood_Rural", "SPI", "WPI"]
columns = [f"{s}_{kind}" for s in series for kind in ("YoY", "MoM")]

# Table 1.a is on the 3rd page of the PDF (index 2)
with pdfplumber.open(PDF) as pdf:
    text = pdf.pages[2].extract_text()

# a data row = a period like "Feb-25" followed by exactly 18 numbers
pattern = re.compile(r"^([A-Za-z]+-\d{2})\s+((?:-?\d+\.\d\s*){18})$")

rows = []
for line in text.split("\n"):
    match = pattern.match(line.strip())
    if match:
        values = [float(x) for x in match.group(2).split()]
        rows.append([match.group(1)] + values)

df = pd.DataFrame(rows, columns=["Period"] + columns)

print(df.shape)
print(df.head())
df.to_csv("data/processed/table_1a_inflation.csv", index=False)

