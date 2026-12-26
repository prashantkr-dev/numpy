import numpy as np

foo = np.array([10, 20, 30, 40, 50])
print(foo)

#index same as normal python.
print(foo[0])
print(foo[3])

foo[1] = 99
print(foo)

#print multiple values with index.
print(foo[[0, 1, 4]]) 

print(foo[[0, 1, 0, 1]]) 


#slicing
print(foo[:2])
print(foo[2:])
print(foo[::2])


#updating multiple values at once
foo[[0, 1, 4]] = [100, 200, 400]
print(foo)