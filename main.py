import numpy as np

arr1 = np.array([10, 20, 30])

arr2 = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

arr3 = np.array([
    [[10, 20], [30, 40]],
    [[50, 60], [70, 80]]
])

print(arr1.ndim)
print(arr2.ndim)
print(arr3.ndim)

print(arr2.shape)
print(arr2.size)
print(arr2.dtype)

arr4 = np.array([10, 20, 30, 40, 50, 60], dtype=float)
print(arr4)

print(arr4[0])
print(arr4[-1])
print(arr2[0,0])
print(arr4[0:4])