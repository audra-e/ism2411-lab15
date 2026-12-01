# ISM2411 Lab 15 — Aggregate & Chart
# Name: Audra

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create charts folder if it does not exist
os.makedirs("charts", exist_ok=True)

# Load the sales data
df = pd.read_csv("data/clean_sales.csv")

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# ==================================================
# EXERCISE 1: Q1 - Revenue by Region
# Business Question: Which region generates the most revenue?
# ==================================================

revenue_by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue",
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

top_region = revenue_by_region.iloc[0]

print("\nEXERCISE 1")
print(
    f"{top_region['region']} had the highest revenue "
    f"at ${top_region['revenue']:,.2f}."
)

# ==================================================
# EXERCISE 2: Q2 - Monthly Revenue Trend
# Business Question: Which month generates the most revenue?
# ==================================================

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

monthly_revenue.columns = ["month", "revenue"]

month_names = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

plt.figure(figsize=(10, 6))

plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    color="green"
)

plt.xticks(range(1, 13), month_names)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak_month = monthly_revenue.loc[
    monthly_revenue["revenue"].idxmax()
]

average_monthly_revenue = monthly_revenue["revenue"].mean()

percentage_above_average = (
    (peak_month["revenue"] - average_monthly_revenue)
    / average_monthly_revenue * 100
    if average_monthly_revenue != 0 else 0
)

print("\nEXERCISE 2")
print(
    f"Month {int(peak_month['month'])} had the highest revenue "
    f"at {percentage_above_average:.2f}% above the monthly average."
)

# ==================================================
# EXERCISE 3: Q3 - Order Size Distribution
# Business Question: How are order values distributed?
# ==================================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="revenue",
    bins=20,
    color="orange"
)

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig("charts/q3_order_distribution.png")
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
skewness = df["revenue"].skew()

print("\nEXERCISE 3")
print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size: ${mean_order:,.2f}")

if skewness > 0.5:
    print(
        "The distribution is right-skewed. "
        "The median is useful because unusually large orders "
        "can pull the mean upward."
    )
elif skewness < -0.5:
    print(
        "The distribution is left-skewed. "
        "The median is useful because unusually small orders "
        "can pull the mean downward."
    )
else:
    print(
        "The distribution is approximately symmetric. "
        "The mean and median provide similar measures of "
        "a typical order."
    )

# ==================================================
# EXERCISE 4: Q4 - Custom Business Question
# Business Question: Which day of the week generates the most revenue?
# A bar chart is appropriate because it compares revenue across
# different weekday categories.
# ==================================================

df["day_of_week"] = df["order_date"].dt.day_name()

day_order = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
]

weekly_revenue = (
    df.groupby("day_of_week")["revenue"]
    .sum()
    .reindex(day_order, fill_value=0)
    .reset_index()
)

plt.figure(figsize=(10, 6))

plt.bar(
    weekly_revenue["day_of_week"],
    weekly_revenue["revenue"],
    color="purple"
)

plt.title("Revenue by Day of the Week")
plt.xlabel("Day of the Week")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("charts/q4_custom.png")
plt.show()

best_day = weekly_revenue.loc[
    weekly_revenue["revenue"].idxmax()
]

print("\nEXERCISE 4")
print(
    f"{best_day['day_of_week']} generated the most revenue "
    f"at ${best_day['revenue']:,.2f}."
)

# ==================================================
# EXERCISE 5: Seaborn Version
# Q1 uses Seaborn instead of Matplotlib.
# Difference: Seaborn provides attractive default styling
# and requires less code for creating the bar chart.
# ==================================================

# Completed in Exercise 1 using sns.barplot()

# ==================================================
# EXERCISE 6: Multiple Aggregations
# Business Question: Which region has the most orders
# and the highest average order value?
# ==================================================

# Use unique order IDs when available.
# Otherwise, count the rows as orders.

order_id_column = next(
    (
        col for col in df.columns
        if col.lower() in ["order_id", "orderid"]
    ),
    None
)

if order_id_column:
    region_summary = df.groupby("region").agg(
        total_revenue=("revenue", "sum"),
        order_count=(order_id_column, "nunique")
    ).reset_index()
else:
    region_summary = df.groupby("region").agg(
        total_revenue=("revenue", "sum"),
        order_count=("revenue", "count")
    ).reset_index()

region_summary["average_order_value"] = (
    region_summary["total_revenue"]
    / region_summary["order_count"]
)

print("\nEXERCISE 6")
print("\nRevenue and Order Count by Region:")
print(region_summary.to_string(index=False))

most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]

highest_average = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

print(
    f"\n{most_orders['region']} had the most orders "
    f"with {int(most_orders['order_count'])} orders."
)

print(
    f"{highest_average['region']} had the highest average "
    f"order value at ${highest_average['average_order_value']:,.2f}."
)

# ==================================================
# EXERCISE 7: Notebook Tidy-Up
# Section comment blocks are used because this is a .py file.
# Each chart has a section heading and business question.
# ==================================================

print("\nEXERCISE 7")
print("Section comment blocks have been added before each chart.")

# ==================================================
# REFLECTION: SELF-ASSESSMENT
# ==================================================

print("\n========== SELF-ASSESSMENT ==========")

# Question 1:
# Each chart has a descriptive title and labeled axes.
# The titles and labels help someone understand the main
# information being presented.

print("\nReflection 1:")
print(
    "The four charts use descriptive titles and labeled axes. "
    "The titles could be improved further by including the "
    "main numerical finding."
)

# Question 2:
# The following findings use actual values from the dataset.

print("\nReflection 2:")

print(
    f"Region {top_region['region']} drove "
    f"${top_region['revenue']:,.2f} in revenue."
)

print(
    f"Month {int(peak_month['month'])} had revenue "
    f"{percentage_above_average:.2f}% above the monthly average."
)

print(
    f"The median order value was ${median_order:,.2f}, "
    f"and the mean order value was ${mean_order:,.2f}."
)

# Question 3:
# Personal reflection:
# The most challenging part was learning how to group data,
# calculate totals, and create charts using Python.
# Practicing these steps will help prepare me for the capstone.

print("\nReflection 3:")
print(
    "The most challenging part was learning how to aggregate "
    "data and create charts. I feel more comfortable using "
    "Pandas and Matplotlib after completing this lab."
)

print("\nLab 15 completed!")