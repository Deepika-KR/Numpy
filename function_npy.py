import numpy as np

arr = np.zeros(5)
print(arr)

arr = np.zeros((2,3))
print(arr)

arr = np.ones(5)
print(arr)

arr = np.ones((2,3))
print(arr)

arr = np.full(5, 10)
print(arr)

arr = np.full((2,3), 8)
print(arr)

arr = np.arange(1,11)
print(arr)

arr = np.arange(1, 11, 2)
print(arr)

arr = np.arange(1,13, 2).reshape(2,3)
print(arr)

arr1 = np.random.randint(1, 9, 5)
print(arr1)

arr2 = np.random.rand(5)
print(arr2)

arr = np.arange(1,13, 2)
arr = arr.reshape(2,3)
print(arr)

arr = arr.flatten()
print(arr)

