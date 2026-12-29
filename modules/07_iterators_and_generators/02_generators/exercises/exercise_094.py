# Module 07.2 — Generators

## EXERCISE 94 — eksperyment z wyczerpywaniem generatora
numbers = [2, 4, 6, 8]
squares = (num ** 2 for num in numbers)
squares
# <generator object <genexpr> at 0x104aaca00>
next(squares)
# 4
sum(squares)
# IMPORTANT !!! Pierwsza wartość (4) została wcześniej pobrana przez next(), więc sum() jej już nie uwzględnił.
# 116
list(squares)
# []
next(squares)
# Traceback (most recent call last):
#   File "<python-input-122>", line 1, in <module>
#     next(squares)
#     ~~~~^^^^^^^^^
# StopIteration

# stan generatora sie wyczerpal. funkcja sum wyczerpala iterator
second_squares = (num ** 2 for num in numbers)
max(second_squares)
# 64
sum(second_squares)
# 0
# Moge uzyc max przed sum. lecz po max iterator jest wyczerpany. poniewaz max musi pobrac wszystkie rekordy, aby stwierdzic czy dana wartosc jest maksymalna.

# teraz rozumiem
