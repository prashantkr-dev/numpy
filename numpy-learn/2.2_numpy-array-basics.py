import numpy as np

arr = np.array([10, 20, 30, 40, 50])
print(arr)

print(arr.ndim)
print(arr.shape)
print(len(arr))


arr_2d = np.array([
    [10, 20, 30, 40, 50],
    [100, 200, 300, 400, 500]
])
print(arr_2d)
print(arr_2d.ndim)
print(arr_2d.shape)
print(len(arr_2d))
print(arr_2d.size)
print(type(arr_2d))
print(arr_2d.dtype)

### NOTE:
# 1. Every element in the array must be of the same type and size.
# 2. If an array's elements are also arrays, those inner arrays must have the same type and number of elements as each other.





foo = np.array([1, 'hello', 2])
print(foo) #uniform data-type, all considered as string.
foo[0] = 'a really really long string'
print(foo)

an_arr = np.array([
    [1, 2, 3, 4],
    [5.5, 6.6, 7.7, 8.8]
])
print(an_arr) # Uniformity of dtype, all considered as floats. 

an_arr2 = np.array([
    [1,2,3,4],
    [1,2]
])
print(an_arr2)