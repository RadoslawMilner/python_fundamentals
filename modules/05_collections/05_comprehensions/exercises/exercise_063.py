# Module 05.5 — Collections: Comprehensions

## EXERCISE 63 - Transformation
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [num ** 2 for num in numbers]
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
even_numbers = [num for num in numbers if num % 2 == 0]
# [2, 4, 6, 8, 10]
even_squares = [num ** 2 for num in numbers if num % 2 == 0]
# [4, 16, 36, 64, 100]
labels = ['even' if num % 2 == 0 else 'odd' for num in numbers]
# ['odd', 'even', 'odd', 'even', 'odd', 'even', 'odd', 'even', 'odd', 'even']
