import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("dataset/cleaned_sales.csv", low_memory = False)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Extract month
df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

# Calculate monthly revenue
monthly_sales = df.groupby("Month")["TotalSales"].sum()

# Create line chart
plt.figure(figsize=(12, 5))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Retail Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visualizations/monthly_revenue.png")
plt.show()

#top 10 revenue generation product 
top_products = (
    df.groupby("Description")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(11, 6))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top 10 Revenue Generating Products")
plt.xlabel("Revenue (£)")
plt.ylabel("Product")

plt.tight_layout()
plt.savefig("visualizations/top_products.png")
plt.show()

#country wise revenue 
country_sales = (
    df.groupby("Country")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(11, 6))

sns.barplot(
    x=country_sales.values,
    y=country_sales.index
)

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")

plt.tight_layout()
plt.savefig("visualizations/country_sales.png")
plt.show()

#order value distribution 
invoice_sales = df.groupby("InvoiceNo")["TotalSales"].sum()

plt.figure(figsize=(10, 5))

plt.hist(invoice_sales, bins=50)

plt.title("Order Value Distribution")
plt.xlabel("Invoice Value (£)")
plt.ylabel("Number of Invoices")

plt.tight_layout()
plt.savefig("visualizations/order_distribution.png")
plt.show()

# Calculate invoice values
invoice_sales = df.groupby("InvoiceNo")["TotalSales"].sum()

# Find the 99th percentile
limit = invoice_sales.quantile(0.99)

# Plot the main distribution
plt.figure(figsize=(10, 5))

sns.histplot(
    invoice_sales[invoice_sales <= limit],
    bins=40,
    kde=True
)

plt.title("Order Value Distribution (Bottom 99%)")
plt.xlabel("Invoice Value (£)")
plt.ylabel("Number of Invoices")

plt.tight_layout()
plt.savefig("visualizations/order_distribution.png")
plt.show()