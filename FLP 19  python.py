import numpy as np

# Read the number of elements (2 <= n <= 100)
n = int(input())

# Read n space-separated integers and convert to a NumPy array
elements = list(map(int, input().split()))[:n]
arr = np.array(elements)

# Compute statistics
max_val = np.max(arr)
min_val = np.min(arr)
mean_val = np.mean(arr)

# Extract elements at odd indices (1, 3, 5, ...) using slicing
odd_index_elements = arr[1::2]

# Add 5 to every element using a vectorized operation
updated_arr = arr + 5

# Display the results
print(f"Maximum: {max_val}")
print(f"Minimum: {min_val}")
print(f"Mean: {mean_val:.2f}")
print(f"Elements at indices 1, 3, 5, ...: {odd_index_elements}")
print(f"Array after adding 5: {updated_arr}")
