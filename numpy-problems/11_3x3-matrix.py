import numpy as np

matrix = np.eye(3)
print(matrix)

# np.eye() - returns an identity matrix

# without eye function:

arr = np.zeros((3,3))
np.fill_diagonal(arr, 1)
print(arr)