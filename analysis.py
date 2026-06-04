import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
print("========== MOBILE SALES DATA ANALYSIS ==========\n")

df = pd.read_csv("mobile_sales.csv")
df.columns = df.columns.str.strip()

print("DATASET LOADED SUCCESSFULLY\n")

# Display Dataset
print("FIRST 5 RECORDS:")
print(df.head())

# Dataset Information
print("\n========== DATASET INFO ==========")
print(df.info())

# Summary Statistics
print("\n========== SUMMARY STATISTICS ==========")
print(df.describe())

# Missing Values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Data Cleaning
df = df.drop_duplicates()
df = df.dropna()

print("\nDATA CLEANING COMPLETED")

# Filter Mobiles Above 30000
print("\n========== MOBILES ABOVE 30000 ==========")
high_price = df[df["PRICE"] > 30000]
print(high_price)

# Filter Customers Age Above 25
print("\n========== CUSTOMERS AGE ABOVE 25 ==========")
age_filter = df[df["AGE"] > 25]
print(age_filter)

# Brand Wise Average Price
print("\n========== BRAND WISE AVERAGE PRICE ==========")
brand_avg = df.groupby("MOBILE")["PRICE"].mean()
print(brand_avg)

# Highest Price Mobile
print("\n========== MOST EXPENSIVE MOBILE ==========")
highest = df.loc[df["PRICE"].idxmax()]
print(highest)

# Insights
print("\n========== INSIGHTS ==========")

print(f"Average Customer Age : {round(df['AGE'].mean(),2)}")
print(f"Highest Mobile Price : ₹{df['PRICE'].max()}")
print(f"Lowest Mobile Price  : ₹{df['PRICE'].min()}")

most_common_brand = df["MOBILE"].mode()[0]
print(f"Most Common Brand    : {most_common_brand}")
# Graph
print("\nGenerating Graph...")

brand_avg.plot(kind="bar")

plt.title("Average Mobile Price By Brand")
plt.xlabel("Mobile Brand")
plt.ylabel("Average Price")

plt.tight_layout()

plt.show()

print("\nPROJECT COMPLETED SUCCESSFULLY")

