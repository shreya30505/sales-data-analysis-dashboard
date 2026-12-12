
import pandas as pd
import numpy as np

# Read the sales CSV file
df = pd.read_csv("data/sales_data.csv")

# Display the first 5 records
print("===== SALES DATA =====")
print(df.head())

# Display dataset information
print("\n===== DATASET INFORMATION =====")
print(df.info())

# Display number of rows and columns
print("\n===== DATASET SHAPE =====")
print(df.shape)

# Check for missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Check duplicate records
print("\n===== DUPLICATE RECORDS =====")
print(df.duplicated().sum())

# Convert date column into datetime format
df["date"] = pd.to_datetime(df["date"])

print("\n===== UPDATED DATA TYPES =====")
print(df.dtypes)

# Calculate Revenue
df["revenue"] = df["quantity"] * df["unit_price"]

# Calculate Profit
df["profit"] = df["quantity"] * (
    df["unit_price"] - df["unit_cost"]
)

# Calculate Profit Margin using NumPy
df["profit_margin"] = np.where(
    df["revenue"] > 0,
    (df["profit"] / df["revenue"]) * 100,
    0
)

# Display calculated columns
print("\n===== SALES WITH REVENUE AND PROFIT =====")
print(df[["product", "quantity", "revenue", "profit", "profit_margin"]])

# Calculate overall totals
print("\n===== TOTAL BUSINESS SUMMARY =====")
print("Total Revenue: Rs.", df["revenue"].sum())
print("Total Profit: Rs.", df["profit"].sum())
print("Total Units Sold:", df["quantity"].sum())
print("Average Profit Margin:", round(df["profit_margin"].mean(), 2), "%")

# 1. Best-selling product by quantity
best_selling = df.groupby("product")["quantity"].sum().sort_values(ascending=False)

print("\n===== BEST-SELLING PRODUCT =====")
print(best_selling)

# 2. Highest revenue product
product_revenue = df.groupby("product")["revenue"].sum().sort_values(ascending=False)

print("\n===== REVENUE BY PRODUCT =====")
print(product_revenue)

# 3. Revenue by category
category_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False)

print("\n===== REVENUE BY CATEGORY =====")
print(category_revenue)

# 4. Revenue by region
region_revenue = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

print("\n===== REVENUE BY REGION =====")
print(region_revenue)

# Convert date into monthly periods
df["month"] = df["date"].dt.strftime("%B")

# Calculate monthly revenue
monthly_sales = df.groupby("month")["revenue"].sum()

print("\n===== MONTHLY SALES ANALYSIS =====")
print(monthly_sales)

# Calculate monthly profit
monthly_profit = df.groupby("month")["profit"].sum()

print("\n===== MONTHLY PROFIT ANALYSIS =====")
print(monthly_profit)

# Find the month with highest revenue
best_month = monthly_sales.idxmax()

print("\nBest Performing Month:", best_month)
print("Highest Monthly Revenue: Rs.", monthly_sales.max())

# FINAL BUSINESS ANALYSIS REPORT

print("\n========== FINAL BUSINESS REPORT ==========")

print("Total Orders:", df["order_id"].nunique())
print("Total Products:", df["product"].nunique())
print("Total Revenue: Rs.", df["revenue"].sum())
print("Total Profit: Rs.", df["profit"].sum())
print("Total Units Sold:", df["quantity"].sum())

print("\nBest-Selling Product:",
      df.groupby("product")["quantity"].sum().idxmax())

print("Highest Revenue Product:",
      df.groupby("product")["revenue"].sum().idxmax())

print("Best Performing Region:",
      df.groupby("region")["revenue"].sum().idxmax())

print("Best Performing Month:", monthly_sales.idxmax())

# Validate important totals
assert df["revenue"].sum() == 574800
assert df["profit"].sum() == 144650
assert df["quantity"].sum() == 87

print("\nAll validation checks passed!")

import matplotlib.pyplot as plt

product_revenue = df.groupby("product")["revenue"].sum()

plt.figure(figsize=(10, 5))
bars = plt.bar(product_revenue.index, product_revenue.values)

plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (Rs.)")

plt.bar_label(bars, fmt="%.0f", padding=3)

plt.tight_layout()
plt.show()

monthly_revenue = df.groupby("month")["revenue"].sum()
month_order = ["January", "February", "March", "April"]

monthly_revenue = monthly_revenue.reindex(month_order)

plt.figure(figsize=(10, 5))
bars = plt.bar(monthly_revenue.index, monthly_revenue.values)

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")

plt.bar_label(bars, fmt="%.0f", padding=3)

plt.tight_layout()
plt.show()

region_profit = df.groupby("region")["profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
bars = plt.bar(region_profit.index, region_profit.values)

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit (Rs.)")

plt.bar_label(bars, fmt="%.0f", padding=3)

plt.tight_layout()
plt.show()

product_quantity = df.groupby("product")["quantity"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
bars = plt.bar(product_quantity.index, product_quantity.values)

plt.title("Quantity Sold by Product")
plt.xlabel("Product")
plt.ylabel("Units Sold")

plt.bar_label(bars, padding=3)

plt.tight_layout()
plt.show()

