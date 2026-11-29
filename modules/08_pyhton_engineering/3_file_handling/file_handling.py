# Module 08.3 — File Handling

# Exercise 121 — File lifecycle
with open("sample.txt", "w", encoding="utf-8") as file:
    print(file.closed)
    file.write("Hello Python")

print(file.closed)

# predict:
# 1. Co zwróci file.closed wewnątrz bloku?
# closed jest atrybutem obiektu pliku, a nie metodą. Dlatego nie znajdziesz go jako closed().
# zwracan boolean
# wewnatrz bloku zwroci false. poniewaz close pliku nastepuja po zakonczeniu boku with

# 2. Co zwróci po opuszczeniu bloku?
# boolean true

# 3. Czy zmienna file nadal istnieje po zakończeniu with?
# Python nie tworzy osobnego scope dla instrukcji with. Zmienna przypisana w bloku pozostaje dostępna po jego zakończeniu.
print(type(file))   # <class '_io.TextIOWrapper'>
# Masz nadal referencję do obiektu pliku, ale zasób jest zamknięty.

# 4. Czy istnienie zmiennej file oznacza, że plik pozostaje otwarty?
# nie

# Exercise 122 — File modes
open("sample.txt", "r")
# operacja sie powiedzie poniewaz plik juz istnieje.

open("sample.txt", "w")
# operacja sie powiedzie. plik zostanie nadpisany poniewaz juz istnieje.

open("sample.txt", "a")
# operacja sie powiedzie. zostanie dopisane ządanie do pliku, poniewaz juz istnieje.

open("sample.txt", "x")
# operacja sie nie powiedzie. powinien pojawic sie wyjatek, jesli bedzie to w bloku with

# IMPORTANT !!! FileExistsError nie wynika z użycia with. Wystąpi już podczas wywołania open().

# Exercise 123 — Read operations
# Załóżmy, że plik zawiera:
'Python\nRuby\nJava\n'
# czytane:
"""
Python
Ruby
Java
"""

# Poznaj trzy metody:
# Method      |	Zachowanie
# read()      |	Odczytuje całą zawartość lub określoną liczbę znaków
# readline()  |	Odczytuje jedną linię
# readlines() |	Zwraca listę wszystkich linii

with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.read(6))       # Python - file pointer now stands BEFORE \n . read(6) nie przesunął kursora za znak końca linii.
    print(file.readline())    # Ruby - Odczytuje pozostałą część bieżącej linii, łącznie ze znakiem końca linii \n.
    print(file.readlines())

# output:
# Python
#
# ['Ruby\n', 'Java\n']

# Exercise 124 — seek() and tell()
# predicted output:
# 124.1 - tell()
with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.tell()) # 0
    print(file.read(6)) # Python
    print(file.tell()) # 6

# 124.2 - seek()
with open("sample.txt", "r", encoding="utf-8") as file:
    file.seek(7) # 7
    print(file.readline()) # Ruby

# 124.3 - seek()
with open("sample.txt", "r", encoding="utf-8") as file:
    file.read(6) # Python
    file.seek(0) # 0
    print(file.readline()) # Python

# Remember: seek() does not shift BY x characters. This moves the cursor to position x among the characters. And returns that new positon

# Exercise 125 — Iterating over files
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line)

# Cały plik ładowany przed iteracją?	Nie
# Kursor przesuwa się podczas iteracji?	Tak
# Kursor po zakończeniu pętli?	EOF
# Druga pętla odczyta dane ponownie?	Nie
# Jak rozpocząć ponownie?	file.seek(0)

# Exercise 126 — read() vs readlines() vs iteration - konsekwencje wyboru metody.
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

# Exercise 127 — readline() i puste linie
# Plik sample.txt:
"""
Python

Ruby
Java
"""

with open("sample.txt", "r", encoding="utf-8") as file:
    first = file.readline()
    second = file.readline()
    third = file.readline()

    print(repr(first))
    print(repr(second))
    print(repr(third))

# predict output:
# 1. Co zwróci każde readline()?
# 'Python\n'
# '\n'
# 'Ruby\n'

# 2. Czy pusta linia oznacza "", czy "\n"?
# "\n"

# 3. Dlaczego tutaj repr(), zamiast zwykłego print()?
# Aby odróżnić:
""
# od:
"\n"
# Zwykły print() nie pozwala łatwo dostrzec tej różnicy. repr() ją ujawnia.

# Exercise 128 — strip(), rstrip() i splitlines()
line = "  Python\n"

print(repr(line.strip()))
print(repr(line.rstrip()))
print(line.splitlines())

# '\n' is a whitespace

# 'Python'
# '  Python'
# ['  Python']

# jaka jest różnica między strip() i rstrip()?
# strip usuwa z przodu i na koncu stringa whitespace.
# rstrip usuwa na koncu stringa whitespace.