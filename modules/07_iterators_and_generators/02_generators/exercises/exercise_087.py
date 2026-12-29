# Module 07.2 — Generators

## EXERCISE 87 - Generator vs ordinary function
def get_numbers(limit):
    return list(range(1, limit + 1))

def generate_numbers(limit):
    for num in range(1, limit + 1):
        yield num

get_numbers(5)
# [1, 2, 3, 4, 5]
generate_numbers(5)
# <generator object generate_numbers at 0x1035bfbc0>
# Różnica:
# - get_numbers(5) natychmiast tworzy listę pięciu elementów.
# - generate_numbers(5) tworzy generator. Liczby będą produkowane dopiero na żądanie.

type(get_numbers(5))
# <class 'list'>
type(generate_numbers(5))
# <class 'generator'>
[get_numbers(5)]
# [[1, 2, 3, 4, 5]]
generated_numbers = generate_numbers(5)
next([generated_numbers])
# Traceback (most recent call last):
#   File "<python-input-150>", line 1, in <module>
#     next([generated_numbers])
#     ~~~~^^^^^^^^^^^^^^^^^^^^^
# TypeError: 'list' object is not an iterator
# Zwróciło TypeError, ponieważ [generated_numbers] tworzy nową listę zawierającą generator. Lista jest iterable, ale sama nie jest iteratorem.
next(iter([generated_numbers]))
# To zwróci obiekt generatora jako pierwszy element listy, a nie pierwszą liczbę z generatora.

next(generated_numbers)
# 1
next(generated_numbers)
# 2
next(generated_numbers)
# 3
next(generated_numbers)
# 4
next(generated_numbers)
# 5
next(generated_numbers)
# Traceback (most recent call last):
#   File "<python-input-140>", line 1, in <module>
#     next(generated_numbers)
#     ~~~~^^^^^^^^^
# StopIteration
