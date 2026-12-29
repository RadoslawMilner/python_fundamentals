# Module 07.2 — Generators

## EXERCISE 88 - Generator state
def manually_produce_numbers():
    print('first')
    yield 1
    print('second')
    yield 2
    print('third')
    yield 3

manually_produce_numbers()
# <generator object manually_produce_numbers at 0x1034f3640>
generator_v = manually_produce_numbers()
# tworzy jeden konkretny generator, którego stan jest zachowywany pomiędzy wywołaniami next().
generator_v
# <generator object manually_produce_numbers at 0x103630280>
type(generator_v)
# <class 'generator'>
next(manually_produce_numbers())
# first
# 1
next(manually_produce_numbers())
# first
# 1
next(manually_produce_numbers())
# first
# 1
next(manually_produce_numbers())
# first
# 1
# BECAUSE: Za każdym razem, gdy wywołujesz manually_produce_numbers(), tworzysz NOWY GENERATOR. EVERY. SINGLE. TIME.
next(generator_v)
# first
# 1
next(generator_v)
# second
# 2
next(generator_v)
# third
# 3
next(generator_v)
# Traceback (most recent call last):
#   File "<python-input-169>", line 1, in <module>
#     next(generator_v)
#     ~~~~^^^^^^^^^^^^^
# StopIteration

# !!! IMPORTANT
# GENERATOR NIE PRZECHOWUJE GOTOWEJ KOLEKCJI WYNIKÓW. ZACHOWUJE STAN WYKONYWANIA.
