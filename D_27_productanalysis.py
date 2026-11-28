import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load your file - change name
df = pd.read_csv(r"C:\Users\Abcom\Documents\transformed_retail_sales.csv")
# Your columns must be: Product, Category, Sales, Profit, OrderID, OrderDate

df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Month'] = df['Order_Date'].dt.to_period('M')

# Profit Margin Formula
df['Profit_Margin'] = (df['Profit'] / df['Sales']) * 100

print(df['Profit_Margin'].head(10))

#TASK 1 - Top 10 Products by Sale
top_10 = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(10)
print(top_10)

top_10.plot(kind='barh', title='Top 10 Products by Sales')
plt.gca().invert_yaxis()
plt.show()

#TASK 2 - Bottom 10 Products
bottom_10 = df.groupby('Product')['Sales'].sum().sort_values(ascending=True).head(10)
print(bottom_10)

bottom_10.plot(kind='barh', color='red', title='Bottom 10 Products by Sales')
plt.gca().invert_yaxis()
plt.show()

#TASK 3 - Most Profitable Products
profitable = df.groupby('Product')['Profit'].sum().sort_values(ascending=False).head(10)
print("Most Profitable Products")
print(profitable)


#TASK 4 - Low-Margin Products (High Sales + Low Margin)
product_stats = df.groupby('Product').agg(
    Sales=('Sales','sum'),
    Profit=('Profit','sum')
)
product_stats['Profit_Margin'] = (product_stats['Profit']/product_stats['Sales'])*100

# High Sales but Low Margin = Margin < 10% and Sales > average
low_margin = product_stats[(product_stats['Profit_Margin'] < 10) & (product_stats['Sales'] > product_stats['Sales'].mean())]
low_margin = low_margin.sort_values('Sales', ascending=False)
print("BUSINESS FINDING - High Sales but Low Profit:")
print("*",low_margin)

#TASK 5 - Declining Products
monthly_sales = df.groupby(['Product','Month'])['Sales'].sum().reset_index()
monthly_sales['Month'] = monthly_sales['Month'].astype(str)

# Pivot to see trend
trend = monthly_sales.pivot(index='Product', columns='Month', values='Sales').fillna(0)
# Find products where last month < avg of previous 2 months
trend['Declining'] = trend.iloc[:,-1] < trend.iloc[:,-3:-1].mean(axis=1)
declining_products = trend[trend['Declining']==True]
print("BUSINESS FINDING - Declining Products:")
print("\n",declining_products.head())

#TASK 6 - Category Performance
category_perf = df.groupby('Category').agg(
    Sales=('Sales','sum'),
    Profit=('Profit','sum'),
    Orders=('Order_ID','count')   # FIXED - Order_ID not OrderID
)

category_perf['Profit_Margin'] = (category_perf['Profit']/category_perf['Sales'])*100
category_perf = category_perf.sort_values('Sales', ascending=False)
print("\nCategory Performance")
print(category_perf)

# Save
category_perf.to_csv('Category_Performance.csv')