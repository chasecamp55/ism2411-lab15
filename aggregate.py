import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import calendar

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

sns.set_theme(style="whitegrid")

# ==========================================
# Exercise 1: Revenue by Region
# Which region generates the most revenue?
# ==========================================

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.figure(figsize=(9, 5))

sns.barplot(data=region_revenue, x="region", y="revenue",
            color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_revenue.iloc[0]
region_average = region_revenue["revenue"].mean()

region_percent = (
    (top_region["revenue"] - region_average)
    / region_average * 100
)

print("\nExercise 1:")
print(f'{top_region["region"]} generated the most revenue '
      f'at ${top_region["revenue"]:,.2f}, which is '
      f'{region_percent:.2f}% above the regional average.')

# Exercise 5: Seaborn version
# Seaborn provides a cleaner appearance and automatically
# applies styling compared with the default Matplotlib bar chart.

# FINDING:
# The South generated the highest revenue at $610,185.68,
# which was 28.56% above the regional average.

# ==========================================
# Exercise 2: Monthly Revenue Trend
# Which month generates the most revenue?
# ==========================================

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values,
         marker="o", color="steelblue")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13), list(calendar.month_abbr)[1:])
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
monthly_average = monthly_revenue.mean()

percent_above = (
    (peak_revenue - monthly_average)
    / monthly_average * 100
)

print("\nExercise 2:")
print(f"{calendar.month_name[peak_month]} had the highest "
      f"revenue at ${peak_revenue:,.2f}, which was "
      f"{percent_above:.2f}% above the monthly average.")

# FINDING:
# December had the highest monthly revenue at $200,429.03,
# which was 25.88% above the monthly average.

# ==========================================
# Exercise 3: Order Size Distribution
# How are individual order values distributed?
# ==========================================

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20,
         color="steelblue", edgecolor="black")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
skewness = df["revenue"].skew()

print("\nExercise 3:")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

if skewness > 0.5:
    print("The distribution is right-skewed, so the median "
          "is more representative because large orders "
          "can increase the mean.")
elif skewness < -0.5:
    print("The distribution is left-skewed, so the median "
          "is more representative because small orders "
          "can decrease the mean.")
else:
    print("The distribution is approximately symmetric, "
          "so the mean and median are both useful measures.")

# FINDING:
# The mean order size was $412.76, while the median was
# $145.00. The distribution is right-skewed, meaning the
# median is more representative of a typical order because
# larger orders increase the mean.

    # ==========================================
# Exercise 4: Average Order Value by Region
# Which region has the highest average order value?
# ==========================================

# A bar chart is appropriate because it compares
# average customer spending across different regions.

average_order = df.groupby("region")["revenue"].mean()
average_order = average_order.sort_values(ascending=False)

plt.figure(figsize=(9, 5))
plt.bar(average_order.index, average_order.values,
        color="seagreen")

plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print("\nExercise 4:")
print(f"{average_order.idxmax()} has the highest average "
      f"order value at ${average_order.max():,.2f}.")

# FINDING:
# The North had the highest average order value at $459.07,
# meaning customers in this region spent the most per order
# on average.

# ==========================================
# Exercise 6: Multiple Aggregations
# ==========================================

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"]
    / region_summary["order_count"]
)

print("\nExercise 6:")
print(region_summary)

most_orders = region_summary["order_count"].idxmax()
highest_aov = region_summary["average_order_value"].idxmax()

print(f"Region with the most orders: {most_orders}")
print(f"Region with the highest average order value: {highest_aov}")

# FINDING:
# The South had the most orders with 1,465 total orders.
# The North had the highest average order value at $459.07.

# ==========================================
# Self-Assessment Reflection
# ==========================================

# Question 1:
# Each of my four charts uses clear titles, labeled axes,
# and appropriate chart types to communicate the main
# findings. These features help someone unfamiliar with
# the dataset understand the information quickly.

# Question 2:
# The South generated $610,185.68 in revenue, which was
# 28.56% above the regional average.
#
# December generated $200,429.03 in revenue, which was
# 25.88% above the monthly average.
#
# The mean order size was $412.76, compared to a median
# of $145.00. The right-skewed distribution indicates
# that larger orders increase the mean, making the median
# a better representation of a typical order.

# Question 3:
# The most challenging part of this lab was calculating
# percentages above the average and determining which
# chart type best represented each business question.
# This lab helped me become more comfortable with grouping
# data, calculating summary statistics, and creating
# visualizations in preparation for the capstone.