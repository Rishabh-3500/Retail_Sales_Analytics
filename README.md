Retail Sales Data Analysis Project

Project Overview

This project focuses on analyzing retail sales data using Python, MySQL, and Power BI to generate meaningful business insights.

The project covers data loading, cleaning, exploratory data analysis, sales analysis, SQL querying, and interactive dashboard development.

Tools and Technologies

- Python: Data processing and analysis
- Pandas: Data manipulation
- Matplotlib & Seaborn: Data visualization
- MySQL: Database management and SQL analysis
- Power BI: Interactive dashboard development

Prerequisites

The following software is required to run or explore this project:

- Python 3.x
- Visual Studio Code (or another Python IDE)
- MySQL Server
- MySQL Workbench
- Microsoft Power BI Desktop
- Git

Python Dependencies

Install the required Python libraries using:

pip install -r requirements.txt

Database

A MySQL database named "retail_db" is used for storing and analyzing the cleaned retail sales data.

Power BI

Microsoft Power BI Desktop is used to create the interactive Retail Sales Dashboard. Open the ".pbix" file to explore the report.

Project Structure

Retail_Sales_Project/
│
├── dataset/
│   ├── cleaned_sales.csv
│   ├── cleaned_transactions.csv
│   ├── Online Retail.xlsx
│   └── sql_ready_sales.csv
│
├── src/
│   ├── clean_data.py
│   ├── data_analysis.py
│   ├── eda.py
│   ├── load_dataset.py
│   ├── mysql_connection.py
│   ├── prepare_sql_data.py
│   ├── sales_analysis.py
│   └── visualize.py
│
├── visualizations/
│   ├── country_sales.png
│   ├── monthly_revenue.png
│   ├── order_distribution.png
│   └── top_products.png
│
├── power_bi/
│   └── Retail_Sales_Dashboard.pbix
│
├── requirements.txt
└── README.md

Project Workflow

1. Load the original retail dataset.
2. Perform exploratory data analysis.
3. Clean and preprocess the dataset.
4. Perform sales analysis using Python.
5. Prepare cleaned data for MySQL.
6. Import the dataset into MySQL.
7. Perform SQL-based sales analysis.
8. Validate Python and SQL analytical results.
9. Build visualizations using Python.
10. Create an interactive Power BI dashboard.

Key Analysis

- Total Revenue
- Total Orders
- Total Customers
- Total Products
- Average Order Value
- Monthly Revenue Trends
- Top 10 Products by Revenue
- Top 10 Countries by Revenue
- Customer Analysis

Power BI Dashboard

The interactive dashboard includes:

- KPI Cards
- Monthly Revenue Trend
- Top 10 Products by Revenue
- Top 10 Countries by Revenue
- Date Slicer
- Country Slicer
- Product Slicer

Data Validation

Sales analysis was performed using both Python and MySQL. The corresponding analytical results were compared and matched.

Author

Created as a Retail Sales Data Analytics portfolio project.