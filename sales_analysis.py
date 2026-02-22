import pandas as pd

# Load dataset
df = pd.read_csv("data/sales.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print("\nUpdated Column Names:")
print(df.columns)

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

print("\nUpdated Data Types:")
print(df.dtypes)

# Create new columns
df['month'] = df['date'].dt.month
df['year'] = df['date'].dt.year

print("\nMonth & Year Columns Added:")
print(df[['date', 'month', 'year']].head())

print("\nTotal Revenue:")
print(df['total_amount'].sum())

monthly_revenue = df.groupby('month')['total_amount'].sum()

print("\nMonthly Revenue:")
print(monthly_revenue)

top_customers = df.groupby('customer_id')['total_amount'].sum().sort_values(ascending=False).head(5)

print("\nTop 5 Customers:")
print(top_customers)

avg_order_value = df['total_amount'].mean()

print("\nAverage Order Value:")
print(avg_order_value)

import matplotlib.pyplot as plt

# Monthly revenue chart
monthly_revenue.plot(kind='bar')

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.show()

# Save cleaned dataset
df.to_csv("data/cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")

# Save cleaned dataset
df.to_csv("data/cleaned_sales.csv", index=False)

print("Cleaned CSV saved successfully!")
