# Module 07.1 — Iterators

## EXERCISE 85
numbers = [1, 2, 3]
iterator = iter(numbers)
type(numbers)
# <class 'list'>
isinstance(numbers, Iterable)
# Traceback (most recent call last):
#   File "<python-input-54>", line 1, in <module>
#     isinstance(numbers, Iterable)
#                         ^^^^^^^^
# NameError: name 'Iterable' is not defined
from collections.abc import Iterable, Iterator

# EXERCISE 85.1
isinstance(numbers, Iterable)
# True

# EXERCISE 85.2
isinstance(numbers, Iterator)
# False

# EXERCISE 85.3
isinstance(iterator, Iterable)
# True

# EXERCISE 85.4
isinstance(iterator, Iterator)
# True
# Dlaczego iterator jest również iterable?
# Python rozróżnia dwa protokoły:
# 1. Iterable protocol -> Obiekt udostępnia metodę:
# __iter__()
# 2. Iterator protocol ->Obiekt udostępnia obie metody:
# __iter__()
# __next__()
# Istotna zasada: __iter__() iteratora zwraca sam iterator.
iter(iterator) is iterator
# True
# Dlatego iterator spełnia również warunki iterable.
# Natomiast lista ma __iter__(), ale nie implementuje własnego __next__().
# Dopiero iter(numbers) zwraca iterator, który posiada oba mechanizmy.
