import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

conn = sqlite3.connect(os.path.join(BASE_DIR, "retail.db"))

orders = pd.read_sql_query("""
SELECT o.OrderDate, p.Price, o.Quantity
FROM orders o
JOIN products p ON o.ProductID = p.ProductID
""", conn)

orders["OrderDate"] = pd.to_datetime(orders["OrderDate"])
orders["Revenue"] = orders["Price"] * orders["Quantity"]

sales_by_month = orders.groupby(orders["OrderDate"].dt.to_period("M"))["Revenue"].sum()

# Convert index to timestamp
sales_by_month.index = sales_by_month.index.to_timestamp()

# Moving average forecast
forecast_value = sales_by_month.tail(3).mean()

print("Last 3 Months Sales:")
print(sales_by_month.tail(3))

print("\nPredicted Next Month Sales:", round(forecast_value, 2))
