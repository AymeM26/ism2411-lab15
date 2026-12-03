# ISM2411 Lab 15 - Aggregate & Chart

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("---Exercise 1---")
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Q1: Which region brings in the most revenue?

rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(rev["region"], rev["revenue"], color="steelblue")
plt.title("Total Revene by Region")
plt.xlabel("Region")
plt.ylabel("Total Revene ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

top = rev.iloc[0]
print(f"Q1: {top['region']} is the top region with ${top['revenue']:,.2f} in revenue")