# Module 05.3 — Collections: Sets

## EXERCISE 56 - Remove Duplicates with Set
numbers = []
seen = set()
new_list = []
for num in numbers:
    if num in seen:
        continue
    new_list.append(num)
    seen.add(num)

# te dwa różne zbiory danych pełnią dwie różne funkcje.
# - new_list - Przechowuje wynik i zachowuje kolejność
# - seen - Szybko sprawdza, czy element już wystąpił
# Złożoność:
# - Iteracja: O(n)
# - Sprawdzanie num in seen: średnio O(1)
# - Dodawanie do zbioru: średnio O(1)
# - Całość: średnio O(n)

# Set Question: Why i cannot define set define with just integer.
# # I see that it must be iterable object? But if so, why then I can add just integer, via method: add?
saw_item = set()
saw_item.add(1)
saw_item
# {1}
type({1})
# <class 'set'>
set(1)
# Traceback (most recent call last):
  # File "<python-input-94>", line 1, in <module>
    # set(1)
    # ~~~^^^
# TypeError: 'int' object is not iterable
set([1])
# {1}
