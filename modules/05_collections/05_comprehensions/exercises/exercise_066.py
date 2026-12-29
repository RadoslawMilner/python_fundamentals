# Module 05.5 — Collections: Comprehensions

## EXERCISE 66 - Set Comprehension
numbers = [1, 2, 2, 3, 3, 4, 5, 5, 6]
set_with_squared = {num ** 2 for num in numbers}
set_with_squared
# {1, 4, 36, 9, 16, 25}
set_with_even = {num for num in numbers if num % 2 == 0}
set_with_even
# {2, 4, 6}
words = ["python", "ruby", "javascript", "go", "java"]
set_with_word_lengths = {len(word) for word in words}
set_with_word_lengths
# {10, 2, 4, 6}
