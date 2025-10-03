import numpy as np
array = np.array([1, 2, 3, 4, 5])
array = np.insert(array, 2, 99)
print(array)  # Output: [ 1  2 99  3  4  5]
# Note: The original array remains unchanged because np.insert returns a new array.