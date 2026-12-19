# Question 1 (End-to-End Sales Data Cleaning & Aggregation - Series, DataFrames, Indexing, Alignment & Cleaning)
# Create a Pandas DataFrame of at least 15 sales transactions (Order_ID, Date, Region, Category, Product, Units_Sold, Unit_Price) containing intentional missing values (NaN) and 2 duplicate rows. Remove duplicates, impute missing values using column median/mode, compute Total_Sales via Series arithmetic & data alignment, filter using loc / iloc, and produce grouped summaries (groupby + agg: sum, mean, count) by Region and Category along with describe().


# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

# Create DataFrame
data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108,
                 109, 110, 111, 112, 113, 114, 115, 103, 108],

    "Date": ["2026-12-01", "2026-12-02", "2026-12-03",
             "2026-12-04", "2026-12-05", "2026-12-06",
             "2026-12-07", "2026-12-08", "2026-12-09",
             "2026-12-10", "2026-12-11", "2026-12-12",
             "2026-12-13", "2026-12-14", "2026-12-15",
             "2026-12-03", "2026-12-08"],

    "Region": ["North", "South", "East", "West", "North",
               "South", "East", "West", "North", "South",
               "East", "West", "North", "South", "East",
               "East", "West"],

    "Category": ["Electronics", "Clothing", "Food", "Electronics",
                 "Clothing", "Food", "Electronics", "Clothing",
                 "Food", "Electronics", "Clothing", "Food",
                 "Electronics", "Clothing", "Food",
                 "Food", "Clothing"],

    "Product": ["Laptop", "Shirt", "Rice", "Mobile", "Jeans",
                "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
                "Jacket", "Rice", "Mobile", "Shirt", "Wheat",
                "Sugar", "Shoes"],

    "Units_Sold": [5, 10, np.nan, 3, 8, 15, 4, 6, 12,
                   2, 7, 10, 5, np.nan, 20, np.nan, 6],

    "Unit_Price": [40000, 800, 50, np.nan, 1200, 40,
                   20000, 1500, 60, 40000, 2500, 50,
                   15000, 800, np.nan, 60, 1500]
}

df = pd.DataFrame(data)

# Display Original Data
print("\n===== ORIGINAL DATA =====")
print(df)

# Check Missing Values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Remove Duplicate Rows
df = df.drop_duplicates()

print("\n===== AFTER REMOVING DUPLICATES =====")
print(df)

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Fill Missing Values Using Median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill Missing Values Using Mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

# Series Arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n===== CLEANED DATA =====")
print(df)

# Data Alignment
print("\n===== SERIES ALIGNMENT =====")

series1 = pd.Series([100, 200, 300], index=["A", "B", "C"])
series2 = pd.Series([10, 20, 30], index=["B", "C", "D"])

print("Series 1:")
print(series1)

print("Series 2:")
print(series2)

print("Aligned Addition:")
print(series1 + series2)

# LOC Indexing
print("\n===== LOC FILTERING =====")
print(df.loc[df["Region"] == "North"])

# ILOC Indexing
print("\n===== ILOC FILTERING =====")
print(df.iloc[0:5, 0:4])

# GroupBy and Aggregation
print("\n===== REGION WISE SUMMARY =====")

region_summary = df.groupby("Region").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(region_summary)

print("\n===== CATEGORY WISE SUMMARY =====")

category_summary = df.groupby("Category").agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(category_summary)

# Descriptive Statistics
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

# Final Summary
print("\n===== FINAL SUMMARY =====")
print("Total Records:", len(df))
print("Total Sales:", df["Total_Sales"].sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Missing Values:")
print(df.isnull().sum())

print("\nSales Data Analysis Completed Successfully!")


