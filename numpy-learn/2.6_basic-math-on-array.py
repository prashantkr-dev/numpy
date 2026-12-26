import numpy as np

foo = np.array([[4,3], [1,0]])
bar = np.array([[1,2], [3,4]])

print(foo + bar)
print(foo - bar)
print(foo * bar)
print(foo/bar)
print(foo @ bar)   #@ - matrix multiplication

print(foo + np.full(shape=(2,2), fill_value=5))
print(foo + 5)