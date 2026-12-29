# Module 08.3 — File Handling

## EXERCISE 128 — Read operations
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

