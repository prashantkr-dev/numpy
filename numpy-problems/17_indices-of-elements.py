# Q17. Get the indices of non-zero elements in an array

import numpy as np
arr = np.array([1, 0, 2, 0, 3, 4, 0])

print("Original Array: ", arr)

print("Indices of non-zero elements: ", np.nonzero(arr))

# np.nonzero(arr) returns a tuple of indices where elements are non-zero.