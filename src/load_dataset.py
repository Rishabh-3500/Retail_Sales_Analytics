import pandas as pd

#Read the data file
df= pd.read_excel("dataset/Online Retail.xlsx")

#display first 5 rows of the data
print(df.head())

#displays total rows and columns
print(df.shape)

#displays all columns
print(df.columns)

#display column information
print(df.info())

#desplays count of null values
print(df.isnull().sum())