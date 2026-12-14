import pandas as pd

# Load cleaned sales dataset
df = pd.read_csv(
    "dataset/cleaned_sales.csv",
    low_memory=False
)

# Select columns required by MySQL
columns = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country",
    "TotalSales"
]

sql_df = df[columns].copy()

# Convert CustomerID to nullable integer
sql_df["CustomerID"] = pd.to_numeric(
    sql_df["CustomerID"],
    errors="coerce"
).astype("Int64")

# Format dates
sql_df["InvoiceDate"] = pd.to_datetime(
    sql_df["InvoiceDate"]
).dt.strftime("%Y-%m-%d %H:%M:%S")

# Save CSV
sql_df.to_csv(
    "dataset/sql_ready_sales.csv",
    index=False
)

print("SQL Dataset Prepared Successfully!")
print("Total Records:", len(sql_df))
print(sql_df.head())
