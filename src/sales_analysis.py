import pandas as pd

# Load dataset
df = pd.read_csv("dataset/cleaned_sales.csv")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# 1. Total Revenue
print("\n1. TOTAL REVENUE")
print(df["TotalSales"].sum())

# 2. Best Selling Products
print("\n2. TOP 10 PRODUCTS BY QUANTITY")
print(
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 3. Top Revenue Products
print("\n3. TOP 10 PRODUCTS BY REVENUE")
print(
    df.groupby("Description")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 4. Country Sales
print("\n4. TOP 10 COUNTRIES")
print(
    df.groupby("Country")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 5. Monthly Sales
print("\n5. MONTHLY SALES")
df["Month"] = df["InvoiceDate"].dt.to_period("M")
monthly_sales = df.groupby("Month")["TotalSales"].sum()
print(monthly_sales)

# 6. Top Customers
print("\n6. TOP 10 CUSTOMERS")
print(
    df.groupby("CustomerID")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 7. Average Order Value
print("\n7. AVERAGE ORDER VALUE")
invoice_sales = df.groupby("InvoiceNo")["TotalSales"].sum()
print(invoice_sales.mean())

print("\nSALES ANALYSIS COMPLETED!")