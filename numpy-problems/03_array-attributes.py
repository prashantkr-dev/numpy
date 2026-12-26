import numpy as np

my_array = np.array([[1, 2], [3, 4], [5, 6], [7, 8]], dtype=np.uint16)

print("The shape of array is: ", my_array.shape)
print("The number of dimension is: ", my_array.ndim)
print("The size of each element in bytes is: ", my_array.itemsize)


# array.shape returns a tuple of integers showing the number of elements along each dimension.
# array.itemsize return the size in bytes of a single element in the array