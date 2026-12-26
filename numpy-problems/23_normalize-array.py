# Exercise 23: Normalize a NumPy array (values between 0 and 1)

import numpy as np
arr = np.array([10, 20, 30, 40, 50])

normalized_arr = (arr - np.min(arr)) / (np.max(arr) - np.min(arr))
print("Normalized Array: ", normalized_arr)