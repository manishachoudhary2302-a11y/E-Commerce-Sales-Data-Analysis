import pandas as pd

# Load Dataset
df = pd.read_csv("data/ecommerce_sales.csv")

# Calculate Total Sales
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Convert Order Date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# BUSINESS INSIGHTS REPORT

print("\n========== BUSINESS INSIGHTS REPORT ==========")

# 1. Total Revenue
total_revenue = df["Total_Sales"].sum()
print("Total Revenue: ₹", total_revenue)

# 2. Total Orders
total_orders = df["Order_ID"].nunique()
print("Total Orders:", total_orders)

# 3. Total Products Sold
total_quantity = df["Quantity"].sum()
print("Total Products Sold:", total_quantity)

# 4. Average Order Value
average_order_value = total_revenue / total_orders
print("Average Order Value: ₹", round(average_order_value, 2))

# 5. Best Selling Product
best_product = df.groupby("Product")["Quantity"].sum().idxmax()
print("Best Selling Product:", best_product)

# 6. Top Customer
top_customer = df.groupby("Customer_Name")["Total_Sales"].sum().idxmax()
print("Top Customer:", top_customer)

# 7. Best Performing Category
best_category = df.groupby("Category")["Total_Sales"].sum().idxmax()
print("Best Performing Category:", best_category)

print("==============================================")

# DATA CLEANING AND DATA QUALITY ANALYSIS

print("\n========== DATA QUALITY REPORT ==========")

# 1. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 3. Check dataset information
print("\nDataset Information:")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# 4. Check negative or zero quantities
print("\nInvalid Quantities:")
print(df[df["Quantity"] <= 0])

# 5. Check invalid prices
print("\nInvalid Prices:")
print(df[df["Unit_Price"] <= 0])

# Save Cleaned Dataset

df.to_csv("reports/cleaned_ecommerce_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")

# EXECUTIVE SUMMARY

print("\n========== EXECUTIVE SUMMARY ==========")

# Total Revenue
total_revenue = df["Total_Sales"].sum()

# Best Selling Product by Revenue
product_sales = df.groupby("Product")["Total_Sales"].sum()
best_product = product_sales.idxmax()

# Best Performing Category
category_sales = df.groupby("Category")["Total_Sales"].sum()
best_category = category_sales.idxmax()

# Top Customer
customer_sales = df.groupby("Customer_Name")["Total_Sales"].sum()
top_customer = customer_sales.idxmax()

# Best Payment Method
payment_sales = df.groupby("Payment_Method")["Total_Sales"].sum()
best_payment = payment_sales.idxmax()

print("Total Revenue: Rs.", total_revenue)
print("Top Revenue Generating Product:", best_product)
print("Best Performing Category:", best_category)
print("Top Customer:", top_customer)
print("Most Used Revenue Generating Payment Method:", best_payment)

# BUSINESS RECOMMENDATIONS

print("\n========== BUSINESS RECOMMENDATIONS ==========")

print("1. Focus on promoting", best_product)
print("2. Increase marketing for", best_category)
print("3. Provide loyalty offers to customers like", top_customer)
print("4. Improve payment experience for", best_payment)
print("5. Monitor monthly sales trends to improve revenue.")




