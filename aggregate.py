import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Exercise 1 - Revenue by region
# Which region generates the most revenue?

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print("\nExercise 1")
print(region_revenue)

plt.figure(figsize=(8,5))
sns.barplot(data=region_revenue, x="region", y="revenue", color="skyblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

#  Exercise 5 - Seaborn version
# Which month generates the most revenue?

df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum()
monthly = monthly.reindex(range(1,13), fill_value=0)

plt.figure(figsize=(10,5))
plt.plot(monthly.index, monthly.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1,13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")

average = monthly.mean()
peak = monthly.max()
percent_above = (peak - average) / average * 100

print("\nExercise 2")
print(monthly)
print("Peak Month:", monthly.idxmax())
print("Average monthly revenue:", round(average,2))
print("Percentage above average:", round(percent_above, 2))

# Exercise 3 - Order size distribution
# How are order revenue amounts distributed?

plt.figure(figsize=(8,5))
plt.hist(df["revenue"], bins=20, color="lightgreen", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("\nExercise 3")
print("Median:", round(df["revenue"].median(), 2))
print("Mean:", round(df["revenue"].mean(), 2))
print("Skewness:", round(df["revenue"].skew(), 2))

# Q1: The South had the highest revenue at #577,070.57

# Q2: December had the highest revenue at $195,214.59,
# which was 30.3% above the monthly average.

# Q3: The distribution is right-skewed because the mean 
# is higher than the median. The median is better for 
# understanding a typical order because large orders
# can increase the mean.

# Exercise 4 - Revenue by product category 
# Which product category generates the most revenue?
# I cgose a bar chart because it makes comparing the categories easier.

category_revenue = df.groupby("product_category")["revenue"].sum().sort_values(ascending=False)

plt.figure(figsize=(10,6))
category_revenue.plot(kind="bar", color="purple")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print("\nExercise 4")
print(category_revenue)

# Exercise 6 - Multiple aggregations
# Which region has the most orders and highest average order value?

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nExercise 6")
print(region_summary.round(2))

print("Most orders:", region_summary["order_count"].idxmax())
print("Highest average order value:", region_summary["average_order_value"].idxmax())

# Exercise 7 - Section comments
# Section headings and business questions are included
# before each chart.

# Exercise 6 Answers
# The South had the most orderswith 1,465 orders.
# The North had the highest average order value at $423.57.

# Self-Assessment

# 1. 
# I think my charts are easy to understand because they 
# have clear titles and labels. I could improve them 
# by adding dollar amounts directly to the bar charts.

# 2. 
# The South generated %577,070.57 in revenue, which
# was about 28.9% above the average regional revenue.

# December generated $195,214.59 in revenue, which
# was 30.3% above the monthly average.

# The average order size was #388.70, while the median
# was $143. The mean was about 171.8% higher than 
# the median because of larger orders.

# 3. 
# The most difficult part was figuring out how to
# group the data and calculate the percentages.
# Once I understood how groupby worked,
# creating the charts got much easier.