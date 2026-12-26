import numpy as np

arr = np.arange(1, 17).reshape(4,4)
print("Array:\n", arr)

first_row = arr[0]
print("First row: ", first_row)

last_col = arr[:, -1]
print("Last column: ", last_col)