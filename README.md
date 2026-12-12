# Sales Data Analysis Dashboard

An interactive sales analytics dashboard built using Python and Streamlit to analyze sales performance, revenue, profit, product trends, and regional performance.

## Project Overview

This project helps users understand sales data through interactive filters, key performance indicators (KPIs), business insights, and visual charts.

## Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Altair
- Matplotlib

## Key Features

- Interactive filters by region, product, and date range.
- KPI tracking for total revenue, total profit, total orders, and units sold.
- Business insights including best-selling product and most profitable region.
- Revenue analysis by product.
- Monthly revenue trends.
- Profit analysis by region.
- Quantity sold by product.
- Filtered dataset display and CSV download.

## Project Structure

```text
sales-data-analysis-dashboard/
├── .streamlit/
│   └── config.toml
├── data/
│   └── sales_data.csv
├── .gitignore
├── analysis.py
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

   `git clone https://github.com/shreya30505/sales-data-analysis-dashboard.git`

2. Navigate to the project folder:

   `cd sales-data-analysis-dashboard`

3. Install the required libraries:

   `pip install -r requirements.txt`

4. Run the Streamlit application:

   `streamlit run app.py`

## Dataset

The project uses a sample sales dataset containing order dates, products, categories, quantities, unit prices, unit costs, and regions.

## Project Purpose

To apply Python programming and data analytics concepts to explore sales data, calculate business metrics, identify trends, and present insights through an interactive dashboard.
