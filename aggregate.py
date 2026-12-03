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

print("---Exercise 3---")
# Q3: What does a typical order look like?
# The distribtion is right-skewed becase mean is greater than median. The few large orgers
# pull the mean up. An analyst should use the median to describe a typical order.  

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="darkorange", edgecolor="black")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Q3: Median order = ${median_order:,.2f}, Mean order = ${mean_order:,.2f}, Skew = {df['revenue'].skew():.2f}")

print("---Exercise 4---")
# Q4: Which day of the week generates the most revenue?
# Chart choice: a bar chart fits because days are discrete categories
# and bars make it easy to compare totals across them.

df["weekday"] = df["order_date"].dt.day_name()
day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
by_day = df.groupby("weekday")["revenue"].sum().reindex(day_order).reset_index()

plt.figure(figsize=(9, 5))
plt.bar(by_day["weekday"], by_day["revenue"], color="mediumpurple")
plt.title("Total Revenue by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()

best_day = by_day.loc[by_day["revenue"].idxmax()]
print(f"Q4: {best_day['weekday']} is the strongest day with ${best_day['revenue']:,.2f}.")

print("---Exercise 5---")

plt.figure(figsize=(8, 5))
sns.barplot(data=rev, x="region", y="revenue", hue="region", palette="Blues_d", legend=False)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

# Seaborn vs matplotlib: Seaborn takes the DataFrame directly with x= and y= column names
# and applies a cleaner default style so it needs less code to look more polished.

print("---Exercise 6---")
# Multiple aggregations: Which region has the most orders and the highest average order value?
# Multiple aggregations with .agg()

summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
).reset_index()
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]
print(summary)

most_orders = summary.loc[summary["order_count"].idxmax(), "region"]
highest_aov = summary.loc[summary["avg_order_value"].idxmax(), "region"]
print(f"Most orders: {most_orders} | Highest avg order value: {highest_aov}")

# Answer: <region> has the most orders. <region> has the highest average order value.

