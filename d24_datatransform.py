import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\Abcom\Documents\Retail_Sales_4000_Records.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"], dayfirst=True)

# Task 1
df["Year"] = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.month_name()
df["Quarter"] = df["Order_Date"].dt.quarter

# Task 2 & 3
df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100
df["Order_Value"] = df["Quantity"] * df["Unit_Price"]

# Task 4
df["Customer_Segment"] = df["Sales"].apply(lambda x: "High Value" if x>10000 else "Medium Value" if x>3000 else "Low Value")

# Task 5 - 6 extra columns
df["Sales_Category"] = pd.cut(df["Sales"], bins=[0,3000,10000,200000], labels=["Low Sales","Medium Sales","High Sales"])
df["Profit_Category"] = np.where(df["Profit"]<0, "Loss", np.where(df["Profit"]<1000, "Low Profit", "High Profit"))
df["Order_Size"] = pd.cut(df["Quantity"], bins=[0,2,5,20], labels=["Small","Medium","Large"])
df["Weekday"] = df["Order_Date"].dt.day_name()
df["Is_Weekend"] = df["Weekday"].isin(["Saturday","Sunday"])
df["Customer_Type"] = np.where(df["Quantity"]>5, "Bulk Buyer", "Regular")

df.to_csv(r"C:\Users\Abcom\Documents\transformed_retail_sales.csv", index=False)
print("All 5 tasks done! Shape:", df.shape)