"""
Runs every query in queries.sql on data/orders.csv, prints the results
and saves the charts into the charts/ folder.

Run:  python analysis.py
Needs: pandas, matplotlib
"""
import os
import re
import sqlite3

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CHARTS = os.path.join(HERE, "charts")
os.makedirs(CHARTS, exist_ok=True)

# 1. Load the CSV into an in-memory SQLite database
orders = pd.read_csv(os.path.join(HERE, "data", "orders.csv"))
con = sqlite3.connect(":memory:")
orders.to_sql("orders", con, index=False)

# 2. Run each query from queries.sql
sql_text = open(os.path.join(HERE, "queries.sql"), encoding="utf-8").read()
blocks = re.split(r"(?m)^-- (Q\d+): ", sql_text)[1:]
results = {}
for qid, body in zip(blocks[::2], blocks[1::2]):
    title, query = body.split("\n", 1)
    df = pd.read_sql_query(query, con)
    results[qid] = df
    print(f"\n{qid}: {title.strip()}")
    print(df.to_string(index=False))

# 3. Charts
TEAL, GREY, RED = "#0f766e", "#94a3b8", "#dc2626"

def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS, name), dpi=150)
    plt.close(fig)

# Chart 1: monthly sales (last 3 months highlighted)
m = results["Q1"]
fig, ax = plt.subplots(figsize=(9, 4))
colors = [RED if mo >= "2025-10" else TEAL for mo in m["month"]]
ax.bar(m["month"].str[5:], m["sales_pkr"] / 1000, color=colors)
ax.set_title("Monthly sales, 2025 (red = last 3 months)")
ax.set_xlabel("Month")
ax.set_ylabel("Sales (PKR thousands)")
ax.spines[["top", "right"]].set_visible(False)
save(fig, "1-sales.png")

# Chart 2: return rate, on-time vs late delivery
d = results["Q4"]
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["On time\n(5 days or less)", "Late\n(more than 5 days)"], d["return_rate_pct"], color=[TEAL, RED])
for i, v in enumerate(d["return_rate_pct"]):
    ax.text(i, v + 1, f"{v}%", ha="center", fontweight="bold")
ax.set_title("Return rate by delivery time")
ax.set_ylabel("Orders returned (%)")
ax.set_ylim(0, max(d["return_rate_pct"]) + 10)
ax.spines[["top", "right"]].set_visible(False)
save(fig, "2-late.png")

# Chart 3: Karachi delivery days before vs after September
k = results["Q5"]
pivot = k.pivot(index="period", columns="area", values="avg_delivery_days")
fig, ax = plt.subplots(figsize=(6, 4))
x = range(len(pivot.index))
ax.bar([i - 0.2 for i in x], pivot["Karachi"], width=0.4, label="Karachi", color=RED)
ax.bar([i + 0.2 for i in x], pivot["Other cities"], width=0.4, label="Other cities", color=GREY)
ax.set_xticks(list(x), [p[3:] for p in pivot.index])
ax.set_title("Average delivery time (days)")
ax.set_ylabel("Days")
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
save(fig, "3-karachi.png")

# Chart 4: return rate by product
p = results["Q3"].sort_values("return_rate_pct")
fig, ax = plt.subplots(figsize=(7, 4))
ax.barh(p["product_category"], p["return_rate_pct"],
        color=[RED if c == "Shoes" else TEAL for c in p["product_category"]])
ax.set_title("Return rate by product (%)")
ax.set_xlabel("Orders returned (%)")
ax.spines[["top", "right"]].set_visible(False)
save(fig, "4-products.png")

print("\nCharts saved to", CHARTS)
