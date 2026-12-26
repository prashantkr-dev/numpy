# Get the positions where elements of array a and b match

import numpy as np

a = np.array([1, 2, 3, 4, 5])
b = np.array([1, 4, 3, 7, 8])

index = np.where(a == b)
print("Positions where elements match: ", index)