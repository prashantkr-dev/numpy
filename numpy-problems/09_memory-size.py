import numpy as np

arr = np.arange(10)
print('Array: ', arr)
print("Memory size in bytes: ", arr.nbytes)


# nbytes is an attribute or property that returns the total number of bytes used by the underlying data elements of an object (size * itemsize).