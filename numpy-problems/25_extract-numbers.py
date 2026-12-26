# Write a code to extract all numbers from an array that are between 5 and 10 (inclusive).

import numpy as np
arr = np.arange(15)
result = arr[(arr >= 5) & (arr <= 10)]
print("Numbers between 5 and 10 (inclusive): ", result)