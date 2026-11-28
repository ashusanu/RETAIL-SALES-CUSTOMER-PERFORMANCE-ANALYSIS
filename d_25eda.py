# DAY 25 - SALES EDA
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load transformed file
df = pd.read_csv(r"C:\Users\Abcom\Documents\transformed_retail_sales.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# --- TASK 1: Total Sales ---
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
print(f"Total Sales: {total_sales}")
print(f"Total Profit: {total_profit}")

# --- TASK 2: Monthly Sales ---
# Order months correctly
month_order = ['January','February','March','April','May','June','July','August','September','October','November','December']
monthly_sales = df.groupby("Month_Name")["Sales"].sum().reindex(month_order)

plt.figure()
monthly_sales.plot(marker='o')
plt.title("Monthly Sales")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.savefig("monthly_sales.png")
plt.show()

# --- TASK 3: Category Sales ---
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print(category_sales)

plt.figure()
category_sales.plot(kind='bar')
plt.title("Category Sales")
plt.ylabel("Sales")
plt.savefig("category_sales.png")
plt.show()

# --- TASK 4: Regional Sales ---
regional_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

plt.figure()
regional_sales.plot(kind='bar')
plt.title("Region Sales")
plt.ylabel("Sales")
plt.savefig("region_sales.png")
plt.show()

# --- TASK 5: Product Sales ---
top10_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10)
bottom10_products = df.groupby("Product")["Sales"].sum().sort_values().head(10)

print("Top 10 Products:\n", top10_products)
print("\nBottom 10 Products:\n", bottom10_products)

plt.figure()
top10_products.plot(kind='barh')
plt.title("Top 10 Products by Sales")
plt.savefig("top10_products.png")
plt.show()

# --- TASK 6: Profit Analysis ---
profit_by_category = df.groupby("Category")["Profit"].sum()
profit_by_region = df.groupby("Region")["Profit"].sum()
profit_by_product = df.groupby("Product")["Profit"].sum().sort_values(ascending=False).head(10)

plt.figure()
profit_by_category.plot(kind='bar', color='green')
plt.title("Profit by Category")
plt.savefig("profit_category.png")
plt.show()

plt.figure()
profit_by_region.plot(kind='bar', color='orange')
plt.title("Profit by Region")
plt.savefig("profit_region.png")
plt.show()

# --- TASK 7: Sales Distribution ---
import pandas as pd
import matplotlib.pyplot as plt

# Load
df = pd.read_csv(r"C:\Users\Abcom\Documents\transformed_retail_sales.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df.columns = df.columns.str.strip() # fix hidden spaces

# --- 1. Monthly Sales Line Chart ---
monthly_sales = df.groupby(df["Order_Date"].dt.to_period("M"))["Sales"].sum()
monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(12,6))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("Monthly Sales Line Chart")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("1_monthly_sales_line.png")
plt.show()

# --- 2. Category Sales Bar Chart ---
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind='bar', color=['skyblue','orange','green'])
plt.title("Category Sales Bar Chart")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("2_category_sales_bar.png")
plt.show()

# --- 3. Region Sales Bar Chart ---
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8,5))
region_sales.plot(kind='bar', color='purple')
plt.title("Region Sales Bar Chart")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("3_region_sales_bar.png")
plt.show()

# --- 4. Top 10 Products Bar Chart ---
top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
top_products.sort_values().plot(kind='barh', color='teal')
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig("4_top_products_bar.png")
plt.show()

# --- 5. Profit by Category ---
profit_by_category = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8,5))
profit_by_category.plot(kind='bar', color='green')
plt.title("Profit by Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("5_profit_category.png")
plt.show()

# --- 6. Profit by Region ---
profit_by_region = df.groupby("Region")["Profit"].sum()

plt.figure(figsize=(8,5))
profit_by_region.plot(kind='bar', color='orange')
plt.title("Profit by Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("6_profit_region.png")
plt.show()

# --- 7. Sales Distribution Histogram ---
plt.figure(figsize=(8,5))
plt.hist(df["Sales"], bins=30, color='grey', edgecolor='black')
plt.title("Sales Distribution")
plt.xlabel("Sales Value")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("7_sales_distribution.png")
plt.show()