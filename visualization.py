import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/ecommerce_sales.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

# Product-wise sales
product_sales = df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False)

# Create bar chart
plt.figure(figsize=(10, 6))
product_sales.plot(kind="bar")

plt.title("Product-wise Sales Analysis")
plt.xlabel("Product")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/product_sales_chart.png", dpi=300, bbox_inches="tight")

plt.show()

# Category-wise Sales Analysis
category_sales = df.groupby("Category")["Total_Sales"].sum()

# Create Pie Chart
plt.figure(figsize=(8, 8))

plt.pie(
    category_sales,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Category-wise Sales Distribution")
plt.tight_layout()

# Save chart
plt.savefig("reports/category_sales_chart.png", dpi=300, bbox_inches="tight")

plt.show()

# Monthly Sales Analysis
df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Create Monthly Sales Chart
plt.figure(figsize=(10, 6))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales (₹)")
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/monthly_sales_chart.png", dpi=300, bbox_inches="tight")

plt.show()

# Payment Method Analysis
payment_sales = df.groupby("Payment_Method")["Total_Sales"].sum()

print("\nPayment Method Analysis:")
print(payment_sales)

# Create Payment Method Chart
plt.figure(figsize=(8, 5))

payment_sales.plot(kind="bar")

plt.title("Sales by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("reports/payment_method_chart.png", dpi=300, bbox_inches="tight")

plt.show()

# Customer-wise Sales Analysis
customer_sales = df.groupby("Customer_Name")["Total_Sales"].sum()

# Sort customers by sales
customer_sales = customer_sales.sort_values(ascending=False)

print("\nCustomer-wise Sales:")
print(customer_sales)

# Top Spending Customer
top_customer = customer_sales.idxmax()

print("\nTop Spending Customer:", top_customer)

# Create Customer Sales Chart
plt.figure(figsize=(10, 6))

customer_sales.plot(kind="bar")

plt.title("Customer-wise Sales Analysis")
plt.xlabel("Customer Name")
plt.ylabel("Total Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/customer_sales_chart.png", dpi=300, bbox_inches="tight")
plt.show()
    

