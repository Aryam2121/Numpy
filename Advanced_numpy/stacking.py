import numpy as np
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
stacked1 = np.vstack((arr1, arr2))
print(stacked1)
stacked2 = np.hstack((arr1, arr2))
print(stacked2)