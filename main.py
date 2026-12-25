import pandas as pd

# Load the sales dataset
df = pd.read_csv("data/ecommerce_sales.csv")

# Display the dataset
print(df)

# Display first 5 records
print("\nFirst 5 Records:")
print(df.head())

# Check rows and columns
print("\nDataset Shape:")
print(df.shape)

# Get dataset information
print("\nDataset Information:")
df.info()
# Convert Order_Date into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Check updated data types
print("\nUpdated Data Types:")
print(df.dtypes)

# Calculate total sales for each order
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Display sales data
print("\nSales Data:")
print(df[["Order_ID", "Product", "Quantity", "Unit_Price", "Total_Sales"]])

# Calculate total revenue
total_revenue = df["Total_Sales"].sum()

print("\nTotal Revenue: ₹", total_revenue)

# Product-wise Sales Analysis
product_sales = df.groupby("Product")["Total_Sales"].sum()

print("\nProduct-wise Sales:")
print(product_sales.sort_values(ascending=False))

# Best Selling Product by Revenue
best_product = product_sales.idxmax()

print("\nTop Revenue Generating Product:", best_product)

# Category-wise Sales Analysis
category_sales = df.groupby("Category")["Total_Sales"].sum()

print("\nCategory-wise Sales:")
print(category_sales.sort_values(ascending=False))

# Best Performing Category
best_category = category_sales.idxmax()

print("\nBest Performing Category:", best_category)

# Customer-wise Sales Analysis
customer_sales = df.groupby("Customer_Name")["Total_Sales"].sum()

print("\nCustomer-wise Sales:")
print(customer_sales.sort_values(ascending=False))

# Top Spending Customer
top_customer = customer_sales.idxmax()

print("\nTop Spending Customer:", top_customer)