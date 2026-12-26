import numpy as np

bar = np.array([
    [5, 10, 15, 20],
    [25, 30, 35, 40],
    [45, 50, 55, 60]
])
print(bar)

#indexing
print(bar[1,2])
print(bar[0])
print(bar[0, None])

#slicing
print(bar[:1])
print(bar[1:3, [-2, -1]])

#changing values
bar[0,0] = -1
print(bar)
bar[1] = bar[2]
print(bar)
bar[[0,1,2], [0,1,2]] = [0, 0, 0]
print(bar)


## 3D Array
zoo = np.array([
    [
        [10,20],
        [30,40],
        [50,60],
    ],
    [
        [11,12],
        [13,14],
        [15,16],
    ]
])
print(zoo)

zoo[0,:,1] = 5
print(zoo)