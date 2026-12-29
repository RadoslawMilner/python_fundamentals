# Module 07.2 — Generators

## EXERCISE 89
# generator:
def running_total(numbers):
    current_sum = 0
    for num in numbers:
        current_sum += num
        yield current_sum

# generator call - wywołanie funkcji generatorowej, która tworzy nowy obiekt generatora
running_total(numbers)
# <generator object running_total at 0x1035bfd80>

# function call - referencja do obiektu funkcji
running_total
# <function running_total at 0x1036b4040>

# incorrect generator call due to lack of argument:
running_total()
# Traceback (most recent call last):
#   File "<python-input-184>", line 1, in <module>
#     running_total()
#     ~~~~~~~~~~~~~^^
# TypeError: running_total() missing 1 required positional argument: 'numbers'

# incorrect next call, poniewaz jest stosowane na wywolaniu funkcji. a ta w przeciwienstwie do generatora nie jest iteratorem.
next(running_total)
# Traceback (most recent call last):
#   File "<python-input-185>", line 1, in <module>
#     next(running_total)
#     ~~~~^^^^^^^^^^^^^^^
# TypeError: 'function' object is not an iterator

# incorrect next call, poniewaz przekazany generator nie ma przekazanego argumentu
next(running_total())
# Traceback (most recent call last):
#   File "<python-input-186>", line 1, in <module>
#     next(running_total())
#          ~~~~~~~~~~~~~^^
# TypeError: running_total() missing 1 required positional argument: 'numbers'

# soft-incorrect next call, poniewaz za kazdym razem tworzymy nowy generator. wiec zaczyna zawsze od poczatku.
next(running_total(numbers))
# 10
next(running_total(numbers))
# 10
next(running_total(numbers))
# 10

# incorrect assigning expression / next call function to variable
# przypisujemy wynik pierwszego next(), czyli int o wartości 10, a nie generator.
# Dlatego późniejsze next(generator_running_total_numbers) kończy się TypeError.
generator_running_total_numbers = next(running_total(numbers))
next(generator_running_total_numbers)
# Traceback (most recent call last):
#   File "<python-input-191>", line 1, in <module>
#     next(generator_running_total_numbers)
#     ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# TypeError: 'int' object is not an iterator

# correct assigning generator to variable. now variable is iterator
generator_running_total_numbers = running_total(numbers)
# thus we can iterate over this new iterator
next(generator_running_total_numbers)
# 10
next(generator_running_total_numbers)
# 30
next(generator_running_total_numbers)
# 60
next(generator_running_total_numbers)
# 100

# till to it is exhausted
next(generator_running_total_numbers)
# Traceback (most recent call last):
#   File "<python-input-205>", line 1, in <module>
#     next(generator_running_total_numbers)
#     ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# StopIteration

# Answer: poniewaz nie wywolujemy calej funkcji od nowa za kazdym razem. uzywamy funkcji next na iteratorze, to return 'next' item from the iterator. ponadto iterator utrzymuje stan w pamieci.
# Kiedy generator napotyka yield, zawiesza wykonanie. Python zachowuje m.in.:
# - aktualne miejsce wykonania funkcji,
# - lokalne zmienne,
# - stan iteracji,
# - kontekst potrzebny do wznowienia wykonania.
# Dlatego current_sum nie jest inicjalizowane ponownie przy każdym next(). generator zachowuje kontekst pomiędzy kolejnymi wywołaniami.
