# Retail Sales & Revenue Analytics Dashboard

A beginner-friendly interactive sales dashboard built with Python, Streamlit, Pandas and Plotly.

## Features
- KPI cards: total revenue, orders, units sold and average order value
- Monthly revenue trend
- Revenue by category
- Top 10 products by revenue
- Revenue by region
- Date, category and region filters
- CSV upload and filtered-data download
- Automatically generated business insights

## Requirements
- macOS, Windows or Linux
- Python 3.10 or newer
- Internet connection for installing Python packages

## Run on macOS
1. Extract the ZIP file.
2. Open Terminal.
3. Change directory to the extracted project folder. Example:
   `cd ~/Downloads/Retail_Sales_Revenue_Analytics`
4. Create a virtual environment:
   `python3 -m venv .venv`
5. Activate it:
   `source .venv/bin/activate`
6. Install packages:
   `pip install -r requirements.txt`
7. Start the dashboard:
   `streamlit run app.py`
8. A browser tab should open. If it does not, copy the Local URL shown in Terminal (usually http://localhost:8501) into your browser.

## CSV format for your own data
Your CSV should contain these columns:
`Order_ID, Order_Date, Product, Category, Quantity, Unit_Price, Discount, Region, City, Revenue`

- `Order_Date` should be a date such as `2025-01-15`.
- `Revenue` should be the final order-line revenue after discount.
- `Discount` should be numeric, for example `0.10` for 10%.

Use the sidebar upload control to load your own CSV.

## Project structure
- `app.py` — dashboard application
- `data/sample_sales_data.csv` — generated demonstration dataset
- `requirements.txt` — Python dependencies
- `README.md` — setup and usage guide

## Important
The included dataset is synthetic sample data, not real company sales. Clearly identify it as sample data in your internship report/demo. Do not upload confidential customer or company data to a public repository.
