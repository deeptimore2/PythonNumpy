import numpy as np

# Create a 1D numpy array
arr = np.array([1, 2, 3, 4, 5])

# Indexing: Access a specific element in the array
element = arr[2] # Returns the element at index 2 (which is 3)
print(element)

# Slicing: Access a range of elements in the array
slice = arr[1:4] # Returns elements at indices 1, 2, and 3
print(slice)

#--Update the array
#arr[1:2]=np.array([8,])
arr[1:2]=[8]
print(arr[1:2])

#--Update the array
arr[1:3]=np.array([9,10])
print(arr)

#-------------------------------------

# Create a 1D numpy array
arr = np.array([1, 2, 3])

# Perform arithmetic operations
sum_arr = arr + 1  # Element-wise sum with scalar 1
prod_arr = arr * 2 # Element-wise product with scalar 2
div_arr = arr / 2  # Element-wise division with scalar 2

# Print the results
print(sum_arr)
print(prod_arr)
print(div_arr)

#----------------------------------------
# Perform aggregate functions
arr_sum = np.sum(arr)           # Sum of all elements
mean_value = np.mean(arr)       # Arithmetic mean [cite: 957, 1258]
median_value = np.median(arr)   # Middle value [cite: 958, 1275]
std_deviation = np.std(arr)     # Standard deviation (spread) [cite: 960, 1297]
arr_min = np.min(arr)           # Minimum value [cite: 1333]
arr_max = np.max(arr)           # Maximum value [cite: 1333]
# Print the results in a readable format
print(f"Sum: {arr_sum}")
print(f"Mean: {mean_value}")
print(f"Median: {median_value}")
print(f"Std Dev: {std_deviation:.2f}") # Formatted to 2 decimal places
print(f"Min: {arr_min}, Max: {arr_max}")


#---------------------------------------
#--------------------------------------
# Create a 2D numpy array
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("Original Matrix:",matrix)

# Transpose the matrix using numpy's attribute
transposed_matrix = matrix.T
print("Transposed Matrix:",transposed_matrix)

# Reshape the transposed matrix into a 3x2 matrix
#reshaped_matrix = transposed_matrix.reshape(3, 2)
#reshaped_matrix = transposed_matrix.reshape(2, 3)
reshaped_matrix = transposed_matrix.reshape(2, 2)

print("reshaped_matrix",reshaped_matrix)
#---------------------------------------
a = np.array([True, True, False, False])
b = np.array([True, False, True, False])
c = np.logical_and(a, b)
print("Loginal AND",c)

d= np.logical_or(a, b)
print("LOgin OR:",d) 

#------------------------------------
#-----------------Unique values-------------------

arr_1d = np.array([3, 1, 2, 3, 4, 2, 5, 1, 6, 4])
unique_elements_1d = np.unique(arr_1d)

print("1D Array:", arr_1d)
print("Unique Elements:", unique_elements_1d)

# Example 2: Find unique elements in a 2D array
arr_2d = np.array([[1, 2, 3],
          [4, 2, 5],
          [1, 6, 4]])
unique_elements_2d = np.unique(arr_2d)
print("2D Array:")
print(arr_2d)
print("Unique Elements:", unique_elements_2d)
