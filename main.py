import numpy as np

iList=[1,2,3,4,5]
print(f"List:{type(iList)}")
np_array = np.array(iList)

print(f"numpy array :{type(np_array)}") # one dimential array
print(np_array)

print(np.arange(1,30))
print(f"(10 to 20 ) step 2:{np.arange(10,20,2)}")
arr=np.arange(-3,10)
print(f"(-3 to 10):{arr} and data type :{type(arr[0])}")

#change the data type
arr1=np.arange(-3,10, dtype='int8')
print(f"(-3 to 10):{arr1} and date type {type(arr1[0])}")
#accessing 2d ARRAY
ndarray = np.array([
    [1,2,3,4,5],
    [34,53,12,56,65]
])

print(ndarray.shape)
print(ndarray.size)
print(ndarray.ndim)


print('=====================')
# Creating arrays with different data types
arr_int32 = np.array([1, 2, 3], dtype=np.int32)
arr_float64 = np.array([1.0, 2.0, 3.0], dtype=np.float64)
arr_complex = np.array([1 + 2j, 3 + 4j], dtype=np.complex128)
# Checking the dtype attribute
# Checking the dtype attribute
print(arr_int32.dtype)     # Output: int32
print(arr_float64.dtype)   # Output: float64
print(arr_complex.dtype)   # Output: complex128
