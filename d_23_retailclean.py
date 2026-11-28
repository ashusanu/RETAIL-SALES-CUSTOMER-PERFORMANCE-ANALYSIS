import pandas as pd

def clean_data(file_path=r"C:\Users\Abcom\Documents\Retail_Sales_4000_Records.csv"):
    df = pd.read_csv(r"C:\Users\Abcom\Documents\Retail_Sales_4000_Records.csv")

    # BEFORE LOG
    print("Before Cleaning Data:")
    print(f"Before: {df.shape[0]} rows")
    print("Nulls:\n", df.isnull().sum())
    print("Duplicates:", df.duplicated().sum())
    print("Data proceed to cleaning...")
    # TASK 3 & 6 - Fix Date Type & Validate Future Dates
    # Your date is in DD-MM-YYYY format
    df['Order_Date'] = pd.to_datetime(df['Order_Date'], format='%d-%m-%Y', dayfirst=True, errors='coerce')

    # Future dates check
    today = pd.Timestamp.today()
    future_count = (df['Order_Date'] > today).sum()
    print(f"Future Dates found: {future_count}")
    # REMOVE future dates for reliable analysis
    df = df[df['Order_Date'] <= today]

    # TASK 3 - Numeric
    df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
    df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')

    # TASK 4 - Invalid Sales
    print(f"Invalid Sales <0: {(df['Sales'] < 0).sum()}") # 0 in your file
    # Profit <0 is allowed (business loss), so don't remove

    # TASK 5 - Standardize Categories
    df['Category'] = df['Category'].str.strip().str.title()
    df['Segment'] = df['Segment'].str.strip().str.title()
    df['Region'] = df['Region'].str.strip().str.title()

    # TASK 2 - Duplicates
    before = df.shape[0] + future_count
    after = df.shape[0]
    print(f"Before: {before}, After removing future dates: {after}")

    df.to_csv("cleaned_retail_sales.csv", index=False)
    return df

clean_data()