import sqlite3
import pandas as pd
import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Connect to DB
conn = sqlite3.connect(os.path.join(BASE_DIR, "retail.db"))

# --------------------------
# 1. Load tables as DataFrames
# --------------------------
customers = pd.read_sql_query("SELECT * FROM customers", conn)
products = pd.read_sql_query("SELECT * FROM products", conn)
orders = pd.read_sql_query("SELECT * FROM orders", conn)

# --------------------------
# 2. Merge tables (JOIN logic)
# --------------------------
merged = orders.merge(customers, on="CustomerID", how="left") \
               .merge(products, on="ProductID", how="left")

# --------------------------
# 3. Add Revenue Column
# --------------------------
merged["Revenue"] = merged["Quantity"] * merged["Price"]

# --------------------------
# 4. Total Sales
# --------------------------
total_sales = merged["Revenue"].sum()

# --------------------------
# 5. Sales by Month
# --------------------------
merged["OrderDate"] = pd.to_datetime(merged["OrderDate"])
sales_by_month = merged.groupby(merged["OrderDate"].dt.to_period("M"))["Revenue"].sum()

# --------------------------
# 6. Top-Selling Products
# --------------------------
top_products = merged.groupby("ProductName")["Revenue"].sum().sort_values(ascending=False)

# --------------------------
# 7. Top Customers
# --------------------------
top_customers = merged.groupby("CustomerName")["Revenue"].sum().sort_values(ascending=False)

# --------------------------
# 8. Print results
# --------------------------
print("\n========== TOTAL SALES ==========")
print(total_sales)

print("\n========== SALES BY MONTH ==========")
print(sales_by_month)

print("\n========== TOP PRODUCTS ==========")
print(top_products)

print("\n========== TOP CUSTOMERS ==========")
print(top_customers)

conn.close()
