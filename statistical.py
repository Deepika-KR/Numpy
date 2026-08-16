import numpy as np

classA = np.array([48, 49, 50, 51, 52]) # mean is 50
classB = np.array([20, 40, 50, 60, 80]) # mean is 50

print(np.mean(classA))
print(np.mean(classB))

print(np.std(classA))
print(np.std(classB))

# Both classes have the same average (50).
# Class A students performed consistently.
# Class B students' performance varies a lot.

##---------------------------------------------------------

p1_stock_returns = [10, 11, 9, 10, 10]
p2_stock_returns = [2, 20, -5, 25, 8]

print(np.mean(p1_stock_returns))
print(np.mean(p2_stock_returns))

print(np.std(p1_stock_returns))
print(np.std(p2_stock_returns))

# copy ( )
arr1 = np.array([10, 20, 30])

arr2 = arr1.copy()
arr2[0] = 100

print(arr1)
print(arr2)

# view ( )

arr1 = np.array([10, 20, 30])
arr2 = arr1.view()

arr2[0] = 300

print(arr1)
print(arr2)