# Sorting a NumPy array based on a specific column

import numpy as np
sampleArray = np.array([[34, 43, 73], [82, 22, 12], [53, 94, 66]])

print("Original array:\n", sampleArray)
sorted_array = sampleArray.sort(axis=1)
print("Sorted array:\n", sorted_array)