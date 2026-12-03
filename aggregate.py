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

print("---Exercise 2---")
# Q2: Which months are our strongest and by how much?

df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(9, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="darkgreen")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()

peak = monthly.loc[monthly["revenue"].idxmax()]
avg_month = monthly["revenue"].mean()
pct_above = (peak["revenue"] / avg_month - 1) * 100
print(f"Q2: Month {int(peak['month'])} was the peak at ${peak['revenue']:,.2f}, {pct_above:.1f}% above the monthly average of ${avg_month:,.2f}.")