# Module 07.2 — Generators

## EXERCISE 92: Generator Expressions
numbers = [2, 5, 8, 11, 14, 17, 20]
even_squares = (num ** 2 for num in numbers if num % 2 == 0)
type(even_squares)
# <class 'generator'>
next(even_squares)
# 4
next(even_squares)
# 64
for num in even_squares:
    print(num)
# 196
# 400
next(even_squares)
# Traceback (most recent call last):
#   File "<python-input-27>", line 1, in <module>
#     next(even_squares)
#     ~~~~^^^^^^^^^^^^^^
# StopIteration


# Generator expression vs Generator function:

# Krótka składnia	                            | Pełna definicja funkcji
# Dobra do prostych transformacji i filtracji |	Dobra do bardziej złożonej logiki
# Nie wymaga yield	                          | Wymaga yield
# Jedno wyrażenie	                            | Dowolny blok instrukcji
# Zwraca generator                            | Wywołanie zwraca generator
