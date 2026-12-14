#eda stands for exploratory data analysis
import pandas as pd 

#load dataste
df=pd.read_excel("dataset/Online Retail.xlsx")

#dataset shape
print(df.shape)

#missing values
print("\n missing values")
print(df.isnull().sum())

#missing customer id
print("\n missing customer id")
print(df["CustomerID"].isnull().sum())

#duplicate records
print("\n total duplicates")
print(df.duplicated().sum())

#statistical summary
print(df.describe())

#unique country
print("\n Total unique Country")
print(df["Country"].nunique())

#unique product
print("\n Total unique Products")
print(df["StockCode"].nunique())

#unique customer
print("\n Total Unique Customers")
print(df["CustomerID"].nunique())

#exploration done
print("\n Exploratory Data Analysis Successfully Executed")


#more exploration


#negative quantity (may represents returns)
print("\n total negative quantity")
print((df["Quantity"] < 0).sum())

#zero or negative price (no products price can be zero or negative so these records must me investigated)
print("\n number of priducts contains price lessthan or equal to 0")
print((df["UnitPrice"] <=0).sum())
print("\n data of priducts contains price lessthan or equal to 0")
print(df["UnitPrice"] <=0)

#cancelled invoice 
print("\n total cancelled invoice")
print(df["InvoiceNo"].astype(str).str.startswith("C").sum())