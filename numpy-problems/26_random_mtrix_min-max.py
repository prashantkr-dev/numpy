# Create a random 3×2 matrix and find its maximum and minimum values

import numpy as np 
from numpy import random

matrix = np.random.rand(3, 2)
max_value = np.max(matrix)
min_value = np.min(matrix)
print(matrix)
print("Max Value: ", max_value)
print("Min Value: ", min_value)