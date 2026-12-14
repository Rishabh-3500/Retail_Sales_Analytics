
import mysql.connector
import pandas as pd

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="2400103500",
    database="retail_db"
)

# Fetch data
query = "SELECT * FROM Sales"

df = pd.read_sql(query, connection)

# Display data
print(df.head())

# Total records
print("Total Records:", len(df))

# Dataset information
print(df.info())

connection.close()
# Statistical summary
print(df.describe())

# Missing values
print(df.isnull().sum())

# Total revenue
print("Total Revenue:", df["TotalSales"].sum())

# Unique customers
print("Unique Customers:", df["CustomerID"].nunique())

# Unique products
print("Unique Products:", df["StockCode"].nunique())