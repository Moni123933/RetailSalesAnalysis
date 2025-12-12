import sqlite3
import pandas as pd
import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
SQL_DIR = os.path.join(BASE_DIR, "sql")

# Connect to SQLite DB
conn = sqlite3.connect(os.path.join(BASE_DIR, "retail.db"))
cursor = conn.cursor()

# Run SQL file
with open(os.path.join(SQL_DIR, "create_tables.sql"), "r") as f:
    cursor.executescript(f.read())

# Load CSV files
customers = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))
products = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))
orders = pd.read_csv(os.path.join(DATA_DIR, "orders.csv"))

# Insert into database
customers.to_sql("customers", conn, if_exists="append", index=False)
products.to_sql("products", conn, if_exists="append", index=False)
orders.to_sql("orders", conn, if_exists="append", index=False)

conn.commit()
conn.close()

print("Data loaded successfully!")
