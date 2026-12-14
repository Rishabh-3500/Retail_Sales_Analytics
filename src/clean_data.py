import pandas as pd

# STEP 1: Load original dataset
df = pd.read_excel("dataset/Online Retail.xlsx")

print("Original Dataset:", df.shape)

# STEP 2: Remove exact duplicate records
df = df.drop_duplicates()

print("After Removing Duplicates:", df.shape)

# STEP 3: Identify missing customer IDs
print("Missing Customer IDs:", df["CustomerID"].isnull().sum())

# STEP 4: Create cancellation flag
df["IsCancelled"] = (
    df["InvoiceNo"].astype(str).str.startswith("C")
)

# STEP 5: Create return flag
df["IsReturn"] = df["Quantity"] < 0

# STEP 6: Create valid price flag
df["ValidPrice"] = df["UnitPrice"] > 0

# STEP 7: Create normal sales dataset
sales_df = df[
    (~df["IsCancelled"]) &
    (~df["IsReturn"]) &
    (df["Quantity"] > 0) &
    (df["ValidPrice"])
].copy()

# STEP 8: Calculate total sales
sales_df["TotalSales"] = (
    sales_df["Quantity"] * sales_df["UnitPrice"]
)

# STEP 9: Save cleaned datasets
df.to_csv(
    "dataset/cleaned_transactions.csv",
    index=False
)

sales_df.to_csv(
    "dataset/cleaned_sales.csv",
    index=False
)

# STEP 10: Display results
print("\nCleaning Completed!")

print("Cleaned Transactions:", df.shape)
print("Valid Sales Records:", sales_df.shape)

print("\nFirst 5 Sales Records:")
print(sales_df.head())

print("\nTotal Revenue:")
print(sales_df["TotalSales"].sum())