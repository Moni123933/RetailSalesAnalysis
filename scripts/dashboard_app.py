# dashboard_app.py
# pip install streamlit pandas scikit-learn

import pandas as pd
import sqlite3
import streamlit as st
from sklearn.linear_model import LinearRegression
import numpy as np
from datetime import datetime, timedelta

# --- Connect to database ---
conn = sqlite3.connect("../retail.db")
cursor = conn.cursor()

# --- Check if tables exist, create dummy data if missing ---
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [t[0] for t in cursor.fetchall()]

if 'customers' not in tables:
    cursor.execute("""
    CREATE TABLE customers (
        CustomerID TEXT PRIMARY KEY,
        CustomerName TEXT
    )
    """)
    cursor.executemany("INSERT INTO customers VALUES (?, ?)", [
        ("C001", "Alice"), ("C002", "Bob"), ("C003", "Charlie"),
        ("C004", "David"), ("C005", "Eva")
    ])

if 'products' not in tables:
    cursor.execute("""
    CREATE TABLE products (
        ProductID TEXT PRIMARY KEY,
        ProductName TEXT,
        Price REAL
    )
    """)
    cursor.executemany("INSERT INTO products VALUES (?, ?, ?)", [
        ("P001", "Laptop", 50000),
        ("P002", "Mouse", 500),
        ("P003", "Keyboard", 1500),
        ("P004", "Monitor", 7000),
        ("P005", "Headphones", 1200)
    ])

if 'orders' not in tables:
    cursor.execute("""
    CREATE TABLE orders (
        OrderID TEXT PRIMARY KEY,
        CustomerID TEXT,
        ProductID TEXT,
        Quantity INTEGER,
        OrderDate TEXT,
        FOREIGN KEY(CustomerID) REFERENCES customers(CustomerID),
        FOREIGN KEY(ProductID) REFERENCES products(ProductID)
    )
    """)
    # Insert dummy orders
    orders_data = []
    base_date = datetime.today() - timedelta(days=90)
    for i in range(1, 21):
        order_id = f"O{i:03d}"
        customer_id = f"C00{(i%5)+1}"
        product_id = f"P00{(i%5)+1}"
        quantity = (i%3)+1
        order_date = (base_date + timedelta(days=i*2)).strftime("%Y-%m-%d")
        orders_data.append((order_id, customer_id, product_id, quantity, order_date))
    cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders_data)

conn.commit()

# --- Read merged data ---
merged = pd.read_sql_query("""
SELECT o.OrderID, o.OrderDate, c.CustomerName, p.ProductName, o.Quantity, p.Price
FROM orders o
JOIN customers c ON o.CustomerID = c.CustomerID
JOIN products p ON o.ProductID = p.ProductID
""", conn)

merged["Revenue"] = merged["Quantity"] * merged["Price"]

# --- Streamlit Dashboard ---
st.title("Retail Sales Dashboard")

# Total Sales
st.subheader("Total Sales")
st.write(f"${merged['Revenue'].sum():,.2f}")

# Monthly Revenue Line Chart
st.subheader("Monthly Revenue")
monthly_rev = merged.groupby(pd.to_datetime(merged["OrderDate"]).dt.to_period("M"))["Revenue"].sum()
st.line_chart(monthly_rev)

# Top 5 Products
st.subheader("Top 5 Products by Revenue")
top_products = merged.groupby("ProductName")["Revenue"].sum().sort_values(ascending=False).head(5)
st.bar_chart(top_products)

# Top 5 Customers
st.subheader("Top 5 Customers by Revenue")
top_customers = merged.groupby("CustomerName")["Revenue"].sum().sort_values(ascending=False).head(5)
st.bar_chart(top_customers)

# Forecast Next Month Sales
st.subheader("Forecast Next 30 Days Revenue")
sales_data = merged.groupby("OrderDate")["Revenue"].sum().reset_index()
sales_data['OrderDate'] = pd.to_datetime(sales_data['OrderDate'])
X = sales_data['OrderDate'].map(pd.Timestamp.toordinal).values.reshape(-1,1)
y = sales_data['Revenue'].values
model = LinearRegression()
model.fit(X, y)

# Predict next 30 days
future_dates = pd.date_range(sales_data['OrderDate'].max() + timedelta(days=1), periods=30)
future_ordinals = future_dates.map(pd.Timestamp.toordinal).values.reshape(-1,1)
forecast = model.predict(future_ordinals)
forecast_df = pd.DataFrame({'Date': future_dates, 'Revenue': forecast})
st.line_chart(forecast_df.set_index('Date'))

st.write("✅ Dashboard ready. All charts updated.")
