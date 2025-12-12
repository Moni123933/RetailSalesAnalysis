Overview

Retail Sales Analysis & Forecasting System leverages Python, SQLite, and Streamlit to:

Clean and merge retail sales data

Detect and remove duplicate orders

Calculate total sales, top products, top customers

Visualize monthly trends interactively

Forecast next month’s revenue using a simple moving average

Designed to be clean, reproducible, and interview-ready.

Folder Structure
RetailSalesAnalysis/
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   └── orders.csv
│
├── scripts/
│   ├── load_data.py          # Load CSVs into SQLite
│   ├── analysis.py           # Generate metrics & summaries
│   ├── forecast.py           # Predict next month revenue
│   └── dashboard_app.py      # Streamlit interactive dashboard
│
├── dashboard/
│   └── charts.ipynb          # Optional Jupyter notebook for exploration
│
├── sql/
│   └── create_tables.sql     # SQL script to create tables
│
├── assets/
│   ├── dashboard_preview.png
│   └── analysis_preview.png
│
├── retail.db                 # SQLite database (auto-generated)
└── README.md

Features

Load CSV data into SQLite

Clean and merge tables

Detect & remove duplicate orders

Key metrics: total sales, monthly sales, top products & customers

Interactive visualizations via Streamlit

Forecast next month’s revenue (3-month moving average)

Professional project structure for portfolio/interview showcase

Installation

Clone the repo:

git clone https://github.com/yourusername/RetailSalesAnalysis.git
cd RetailSalesAnalysis


Install required packages:

pip install pandas numpy matplotlib streamlit


Ensure CSV files are in data/:

customers.csv

products.csv

orders.csv

Usage
1. Load Data into Database
python scripts/load_data.py


Creates retail.db and loads all CSVs.

2. Run Analysis
python scripts/analysis.py


Generates:

Total sales

Monthly sales

Top products

Top customers

Preview:

3. Launch Streamlit Dashboard
cd scripts
streamlit run dashboard_app.py


Open the local URL in the browser.
Dashboard features:

Total sales card

Monthly sales line chart

Top products bar chart

Top customers bar chart

Preview GIF (replace with your own GIF for live interaction):

4. Forecast Next Month Sales
python scripts/forecast.py


Outputs:

Last 3 months’ sales

Predicted revenue for next month

Key insights: top customers, best-selling products, monthly trends

Skills Demonstrated

Python: Pandas, NumPy, Matplotlib, Streamlit

SQL: SQLite, joins, aggregations

ETL: CSV → Database → Analysis

Data Handling: Cleaning, duplicate detection, merging

Business Logic: Sales metrics, forecasting, visualization