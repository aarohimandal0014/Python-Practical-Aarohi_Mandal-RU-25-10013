# Question 2 (NumPy Numerical Weather/Sales Matrix Analyzer - Array Creation, Indexing, Slicing, Reshaping & Broadcasting)
# Simulate a 30-day dataset of 4 stores/cities by creating a 1D NumPy array of 120 random values and reshaping it into a (30, 4) matrix (plus a (3, 10, 4) weekly view). Compute row-wise/column-wise statistics (sum, mean, std, argmax), extract specific week/store slices, use boolean indexing to isolate outliers above the 90th percentile, apply broadcasting to normalize/convert values (e.g., percentage share or tax), and replace invalid values with masked medians.

# NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

# Random Dataset
np.random.seed(42)

data = np.random.randint(100, 1000, 120)

# Reshape Array
matrix = data.reshape(30, 4)

print("===== 30 DAYS DATASET =====")
print(matrix)

# Add Invalid Values
matrix = matrix.astype(float)
matrix[2, 1] = np.nan
matrix[10, 2] = np.nan
matrix[20, 3] = np.nan

print("\n===== DATA WITH INVALID VALUES =====")
print(matrix)

# Replace Invalid Values Using Masked Median
masked_data = np.ma.masked_invalid(matrix)

medians = np.ma.median(masked_data, axis=0)

cleaned_data = masked_data.filled(medians)

print("\n===== CLEANED DATA =====")
print(cleaned_data)

# Weekly View
weekly_data = cleaned_data.reshape(3, 10, 4)

print("\n===== WEEKLY DATA =====")
print(weekly_data)

# Row-wise Statistics
print("\n===== ROW-WISE STATISTICS =====")

print("Row Sum:", np.sum(cleaned_data, axis=1))
print("Row Mean:", np.mean(cleaned_data, axis=1))
print("Row Standard Deviation:", np.std(cleaned_data, axis=1))
print("Row Argmax:", np.argmax(cleaned_data, axis=1))

# Column-wise Statistics
print("\n===== COLUMN-WISE STATISTICS =====")

print("Column Sum:", np.sum(cleaned_data, axis=0))
print("Column Mean:", np.mean(cleaned_data, axis=0))
print("Column Standard Deviation:", np.std(cleaned_data, axis=0))
print("Column Argmax:", np.argmax(cleaned_data, axis=0))

# Extract Specific Week
print("\n===== FIRST WEEK DATA =====")
print(weekly_data[0])

# Extract Specific Store
print("\n===== STORE 1 DATA =====")
print(cleaned_data[:, 0])

# Extract Specific Week and Store
print("\n===== WEEK 2, STORE 3 =====")
print(weekly_data[1, :, 2])

# Boolean Indexing
percentile_90 = np.percentile(cleaned_data, 90)

outliers = cleaned_data[cleaned_data > percentile_90]

print("\n===== OUTLIERS =====")
print("90th Percentile:", percentile_90)
print("Outlier Values:", outliers)

# Broadcasting - Percentage Share
row_totals = np.sum(cleaned_data, axis=1, keepdims=True)

percentage_share = (cleaned_data / row_totals) * 100

print("\n===== PERCENTAGE SHARE =====")
print(percentage_share)

# Broadcasting - 18% Tax
tax = cleaned_data * 0.18
total_with_tax = cleaned_data + tax

print("\n===== VALUES WITH 18% TAX =====")
print(total_with_tax)

# Final Summary
print("\n===== FINAL SUMMARY =====")
print("Total Days:", cleaned_data.shape[0])
print("Total Stores:", cleaned_data.shape[1])
print("Total Values:", cleaned_data.size)
print("Total Sales:", np.sum(cleaned_data))

print("\nAnalysis Completed Successfully!")
