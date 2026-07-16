#----Example 1 - import numpy array

import numpy as np

#----Example 2 - Creating iD NumPy Arrays- from the List----------------
# Create a 1D NumPy array from a Python list
print("----Example 2 - Creating iD NumPy Arrays- from the List-----------")
python_list_1d = [1, 2, 3, 4, 5]
numpy_array_1d = np.array(python_list_1d)

# Explore the attributes of NumPy arrays
shape_1d = numpy_array_1d.shape
size_1d = numpy_array_1d.size
data_type_1d = numpy_array_1d.dtype

print("1D NumPy Array:")
print("Array:", numpy_array_1d)
print("Shape:", shape_1d)
print("Size:", size_1d)
print("Data Type:", data_type_1d)

#----Example  3: Statistical and Mathematical Functions----------------

print("----Example  3: Statistical and Mathematical Functions-----------")
# Creating two 1D NumPy arrays
arr1 = np.array([10, 20, 30, 40])
arr2 = np.array([2, 4, 6, 8])

# 1. Element-wise Addition
addition = arr1 + arr2

# 2. Element-wise Subtraction
subtraction = arr1 - arr2

# 3. Element-wise Multiplication
multiplication = arr1 * arr2

# 4. Element-wise Division
division = arr1 / arr2

print("Array 1:", arr1)
print("Array 2:", arr2)
print("-" * 30)
print("Addition Result:      ", addition)       # [12, 24, 36, 48]
print("Subtraction Result:   ", subtraction)    # [8, 16, 24, 32]
print("Multiplication Result:", multiplication) # [20, 80, 180, 320]
print("Division Result:      ", division)       # [5.0, 5.0, 5.0, 5.0]

#----Example  4: Statistical and Mathematical Function ----------------

print("----Example  4: Statistical and Mathematical Function -----------")

# 1. Create a 1D NumPy array (Dataset)
data = np.array([85, 90, 78, 92, 88, 85, 95])

# 2. Measures of Central Tendency
# Calculates the arithmetic average [cite: 1258]
mean_val = np.mean(data)

# Identifies the middle value in the ordered list [cite: 1275]
median_val = np.median(data)

# 3. Measures of Dispersion (Variability)
# The average distance from the mean [cite: 1294, 1297]
std_dev = np.std(data)

# The average of the squared distances from the mean [cite: 1295, 1315]
variance_val = np.var(data)

# The difference between the highest and lowest values [cite: 1293, 1333]
data_range = np.max(data) - np.min(data)

print(f"Mean Score: {mean_val:.2f}")
print(f"Median Score: {median_val}")
print(f"Standard Deviation: {std_dev:.2f}")
print(f"Variance: {variance_val:.2f}")
print(f"Range: {data_range}")

#----Example 5: Slicing and Indexing----------------

print("----Example 5: Slicing and Indexing -----------")
# Slicing and Indexing
sliced_array = numpy_array_1d[1:4]  # Slice elements from index 1 to 3
index_condition = numpy_array_1d > 3  # Create a boolean index condition

print("\nSliced Array:")
print(sliced_array)

print("\nBoolean Indexing:")
print("Original Array:", numpy_array_1d)
print("Index Condition:", index_condition)
print("Filtered Elements:", numpy_array_1d[index_condition])

# Combining Slicing and Indexing
combined_result = numpy_array_1d[1:4][numpy_array_1d[1:4] > 3]

print("\nCombined Slicing and Indexing:")
print("Original Array:", numpy_array_1d)
print("Filtered Elements:", combined_result)

#----Example 6:  Real-world example of using NumPy---------------

print("----Example 6:  Real-world example of using NumPy -----------")

# Suppose you have a year's worth of daily temperature data in Celsius
temperature_data = np.array([22.3, 23.1, 24.5, 25.8, 23.6, 26.7, 27.9, 29.2, 30.5, 24.7, 23.4, 22.1, 25.3, 26.4, 28.7, 29.8, 31.2, 32.4, 30.7, 29.5, 27.8, 26.6, 23.9, 22.5, 24.1, 25.7, 27.3, 29.6, 31.0, 33.1, 31.9])


# Calculate the mean, median, and standard deviation
mean_temperature = np.mean(temperature_data)
median_temperature = np.median(temperature_data)
std_deviation_temperature = np.std(temperature_data)


print("Mean Temperature:", mean_temperature)
print("Median Temperature:", median_temperature)
print("Standard Deviation:", std_deviation_temperature)


# Convert temperatures to Fahrenheit
temperature_data_fahrenheit = (temperature_data * 9/5) + 32


# Find days with temperatures above a certain threshold (e.g., 30°C)
hot_days = temperature_data[temperature_data > 30]


# Count the number of hot days
num_hot_days = len(hot_days)


print("Number of Hot Days:", num_hot_days)


# Calculate the total cooling degree days for the year
# Cooling degree days represent the cumulative amount of cooling required to maintain a comfortable indoor temperature.
# In this example, we'll consider a base temperature of 20°C.
base_temperature = 20
cooling_degree_days = np.sum(np.maximum(temperature_data - base_temperature, 0))


print("Cooling Degree Days:", cooling_degree_days)