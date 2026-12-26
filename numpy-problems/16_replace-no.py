# Q16. Replace all odd numbers in a NumPy array with -1

import numpy as np

arr = np.arange(1, 11)
print("Original Array: ", arr)

arr[arr % 2 == 1] = -1
print("Array after replacing odd numbers with -1: ", arr)
