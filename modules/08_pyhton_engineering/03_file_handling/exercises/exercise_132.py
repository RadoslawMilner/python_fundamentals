# Module 08.3 — File Handling

## EXERCISE 132 — readline() i puste linie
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

