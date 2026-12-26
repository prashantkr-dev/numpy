import numpy as np

print(np.array(['a', 'b', 'c']))

print(np.zeros(shape=3))
print(np.zeros(shape=(3,5)))

# to print custom value in n*m form.
print(np.full(shape=(3,5), fill_value='cat'))

# print evenly spaced values within a given interval.
print(np.arange(1, 5, 2))  #start, stop, step
print(np.arange(10))

# random n*m matrix within a specified range.
print(np.random.randint(1, 7, (2,3)))  #low, high, size