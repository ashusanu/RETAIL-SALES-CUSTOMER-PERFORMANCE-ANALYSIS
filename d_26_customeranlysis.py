import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Abcom\Documents\transformed_retail_sales.csv")
df.columns = df.columns.str.strip()

# ---------- TASK 1: Customer Revenue ----------
customer_sales = df.groupby("Customer_ID")["Sales"].sum().sort_values(ascending=False)
print(customer_sales.head())

# ---------- TASK 2: Top Customers ----------
top10_customers = customer_sales.head(10)
top20_customers = customer_sales.head(20)

print("\nTop 10 Customers:\n", top10_customers)
print("\nTop 20 Customers:\n", top20_customers)
# ---------- TASK 3: Average Customer Spending ----------
total_sales = df["Sales"].sum()
total_customers = df["Customer_ID"].nunique()
avg_spending = total_sales / total_customers

print(f"\nTotal Sales: {total_sales}")
print(f"Total Unique Customers: {total_customers}")
print(f"Average Spending per Customer: {avg_spending:.2f}")

# ---------- TASK 4: Repeat Customers ----------
orders_per_customer = df.groupby("Customer_ID")["Order_ID"].nunique()
repeat_customers = orders_per_customer[orders_per_customer > 1]
one_time_customers = orders_per_customer[orders_per_customer == 1]

print(f"\nRepeat Customers Count: {len(repeat_customers)}")
print(f"One-Time Customers Count: {len(one_time_customers)}")
print(f"Repeat Rate: {len(repeat_customers)/total_customers*100:.2f}%")

# ---------- TASK 5: Customer Contribution ----------
customer_contribution = (customer_sales / total_sales) * 100
customer_contribution_df = pd.DataFrame({
    'Total_Sales': customer_sales,
    'Contribution_%': customer_contribution
})

print("\nCustomer Contribution:\n", customer_contribution_df.head(10))
print(f"\nTop 10 customers contribute {customer_contribution_df.head(10)['Contribution_%'].sum():.2f}% of total revenue")

# ---------- TASK 6: Customer Segments ----------
# Define segments based on sales
# High Value > 80th percentile, Medium > 50th, Low <= 50th
high_threshold = customer_sales.quantile(0.8)
medium_threshold = customer_sales.quantile(0.5)

def segment_customer(sales):
    if sales >= high_threshold:
        return "High Value"
    elif sales >= medium_threshold:
        return "Medium Value"
    else:
        return "Low Value"

customer_segments = customer_sales.apply(segment_customer)
segment_counts = customer_segments.value_counts()

print("\nSegment Thresholds:")
print(f"High Value: >= {high_threshold:.2f}")
print(f"Medium Value: >= {medium_threshold:.2f}")
print(f"Low Value: < {medium_threshold:.2f}")
print("\nSegment Counts:\n", segment_counts)

# ---------- TASK 7: Visualizations ----------

# 1. Top 10 Customers Bar Chart
plt.figure(figsize=(10,6))
top10_customers.sort_values().plot(kind='barh', color='darkblue')
plt.title("Top 10 Customers by Sales")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.savefig("1_top10_customers.png")
plt.show()


# 2. Customer Contribution (Top 10)
plt.figure(figsize=(10,6))
plt.pie(customer_contribution.head(10).values, labels=customer_contribution.head(10).index, autopct='%1.1f%%')
plt.title("Top 10 Customers Contribution to Total Revenue")
plt.tight_layout()
plt.savefig("2_customer_contribution.png")
plt.show()


# 3. Customer Segment Distribution
plt.figure(figsize=(8,5))
segment_counts.plot(kind='bar', color=['gold','silver','brown'])
plt.title("Customer Segment Distribution")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("3_segment_distribution.png")
plt.show()
