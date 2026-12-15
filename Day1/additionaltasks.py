# Statistical calculations
import numpy as np
marks = np.array([85, 45, 90, 35, 78, 60, 95, 25, 88, 70])

print("=......STATISTICAL ANALYSIS......=")

print("Mean:", np.mean(marks))

print("Median:", np.median(marks))

print("Standard Deviation:", np.std(marks))

print("Variance:", np.var(marks))

print("Minimum:", np.min(marks))

print("Maximum:", np.max(marks))

print("Range:", np.ptp(marks))

print("50th Percentile:", np.percentile(marks, 50))

print("75th Quantile:", np.quantile(marks, 0.75))

print("Average:", np.average(marks))

print("Maximum Index:", np.argmax(marks))

print("Minimum Index:", np.argmin(marks))

x = np.array([10, 20, 30, 40, 50])
y = np.array([20, 40, 60, 80, 100])

print("Correlation:\n", np.corrcoef(x, y))
print("Covariance:\n", np.cov(x, y))

# Statistical calculations

marks = np.array([10, 20, 30, 40, 50])

print("=........ AGGREGATION ANALYSIS ......=")

print("Total:", np.sum(marks))

print("Product:", np.prod(marks))

print("Minimum:", np.min(marks))

print("Maximum:", np.max(marks))

print("Mean:", np.mean(marks))

print("Median:", np.median(marks))

print("Standard Deviation:", np.std(marks))

print("Variance:", np.var(marks))

print("All Above Zero:", np.all(marks > 0))

print("Any Marks Above 40:", np.any(marks > 40))

print("Non-Zero Count:", np.count_nonzero(marks))

print("Cumulative Sum:", np.cumsum(marks))

print("Cumulative Product:", np.cumprod(marks))

data = np.array([10, 20, np.nan, 40, 50])
print("NaN Sum:", np.nansum(data))

print("NaN Mean:", np.nanmean(data))

print("NaN Maximum:", np.nanmax(data))

print("NaN Minimum:", np.nanmin(data))

# Axis calculations

marks = np.array([
    [80, 90, 70],
    [60, 75, 85],
    [95, 88, 92]
])

print("Original Array:")
print(marks)

print("Sum of Rows:")
print(np.sum(marks, axis=1))

print("Sum of Columns:")
print(np.sum(marks, axis=0))