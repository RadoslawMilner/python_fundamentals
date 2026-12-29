# Module 08.3 — File Handling

## EXERCISE 131 — read() vs readlines() vs iteration - konsekwencje wyboru metody.
# Jest sobie plik zawierający 10 GB danych tekstowych.
# Które rozwiązanie wybierzesz i dlaczego?

# A:
with open("large.txt", "r", encoding="utf-8") as file:
    data = file.read()
# B:
with open("large.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
# C:
with open("large.txt", "r", encoding="utf-8") as file:
    for line in file:
        process(line)

# - read() — potrzebujesz całej zawartości jako jednego ciągu znaków.
# - readlines() — potrzebujesz listy linii, np. do wielokrotnego indeksowania.
# - Iteracja — potrzebujesz przetwarzać dane sekwencyjnie, bez ładowania całości do pamięci.

# Jeszcze jedna istotna rzecz: jeżeli process(line) przechowuje wszystkie linie w innej liście, to tracisz korzyść pamięciową iteracji.

