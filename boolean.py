import numpy as np

arr = np.array([10, 20, 30, 40, 50])
result = arr[arr > 25]
print(result)


arr = np.array([1, 2, 3, 4, 5, 6])
even_numbers = arr[arr % 2 == 0]
print(even_numbers)


arr = np.array([40, 10, 30, 20])
result = np.sort(arr)