import numpy as np
array = np.array([1, 2, 3])
array = np.append(array, [4, 5])
print(array)  # Output: [1 2 3 4 5]
# Note: The original array remains unchanged because np.append returns a new array.
