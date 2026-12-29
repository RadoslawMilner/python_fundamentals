# Module 07.2 — Generators

## EXERCISE 93 — Generator expression jako argument funkcji
numbers = [12, 5, 18, 7, 24, 3, 30, 9]

# EXERCISE 93.1
sum(num for num in numbers if num % 2 == 0)
# 84

# EXERCISE 93.2
count_above_10 = 0
for num in (num for num in numbers if num > 10):
    count_above_10 += 1

count_above_10
# 4

# EXERCISE 93.3
max(num ** 2 for num in numbers if num % 2 != 0)
# 81

# EXERCISE 93.4
sum(num for num in numbers if num >= 10) / sum(
    1 for _ in numbers if _ >= 10
)
# 21.0

# sum() przechodzi przez generator i konsumuje wszystkie jego wartości.
# dlatego:
squares = (num ** 2 for num in numbers)
squares
# <generator object <genexpr> at 0x10499f2a0>
sum(squares)
# 2108
sum(squares)
# 0
total = sum(squares)
total
# 0
# i tym dalej:
largest = max(squares)
# Traceback (most recent call last):
#   File "<python-input-114>", line 1, in <module>
#     largest = max(squares)
# ValueError: max() iterable argument is empty
