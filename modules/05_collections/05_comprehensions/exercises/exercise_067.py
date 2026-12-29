# Module 05.5 — Collections: Comprehensions

## EXERCISE 67 - Nested Comprehensions

# EXERCISE 67.1 - Flatten
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]
flattened = [num for row in matrix for num in row]
flattened
[1, 2, 3, 4, 5, 6]

# EXERCISE 67.2 - Filter nested elements
flattened_even = [num for row in matrix for num in row if num % 2 == 0]
flattened_even
# [2, 4, 6]

# EXERCISE 67.3 - Transform nested elements
flattened_squared = [num ** 2 for row in matrix for num in row]
flattened_squared
# [1, 4, 9, 16, 25, 36]

# EXERCISE 67.4 - Nested filtering
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
flattened_squared_above_5 = [num ** 2 for row in matrix for num in row if num > 5]
flattened_squared_above_5
# [36, 49, 64, 81]
