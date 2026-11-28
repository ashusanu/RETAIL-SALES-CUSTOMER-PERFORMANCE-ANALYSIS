import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Abcom\Documents\transformed_retail_sales.csv")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
#print(df.columns.tolist())

# KPI 1 - Total Revenue
total_revenue = df['Sales'].sum()
print(f"\n Total Revenue: ₹{total_revenue:,.2f}")


# KPI 2 - Total Profit
total_profit = df['Profit'].sum()
print(f"\n Total Profit: ₹{total_profit:,.2f}")


# KPI 3 - Total Orders
total_orders = df['Order_ID'].nunique()
print(f"\nTotal Orders: {total_orders}")


# KPI 4 - Total Customers
total_customers = df['Customer_ID'].nunique()
print(f"\nTotal Customers: {total_customers}")

# KPI 5 - AOV
aov = total_revenue / total_orders if total_orders != 0 else 0
print(f"\nAOV: ₹{aov:,.2f}")


# KPI 6 - Profit Margin
profit_margin = (total_profit / total_revenue * 100) if total_revenue != 0 else 0
print(f"\nProfit Margin: {profit_margin:.2f}%")



# KPI 7 - Growth % (Example: Monthly Growth)
monthly_revenue = df.groupby(df['Order_Date'].dt.to_period('M'))['Sales'].sum()
monthly_growth = monthly_revenue.pct_change() * 100
print("\nMonthly Growth %:")

print("\n",monthly_growth)

# KPI Summary DataFrame for Dashboard
kpi_summary = pd.DataFrame({
    'KPI': ['Total Revenue', 'Total Profit', 'Total Orders', 'Total Customers', 'AOV', 'Profit Margin %'],
    'Value': [total_revenue, total_profit, total_orders, total_customers, round(aov, 2), round(profit_margin, 2)]
})
print(kpi_summary)
