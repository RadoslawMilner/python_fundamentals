# Module 08.3 — File Handling

## EXERCISE 138 — read(size) and cursor position
# Załóżmy, że sample.txt zawiera:
# Python
# Ruby
# Java

with open('sample.txt', 'r', encoding='utf-8') as file:
    first = file.read(6)
    second = file.read(4)
    third = file.read()

    print(repr(first))
    print(repr(second))
    print(repr(third))

    print(len(first) + len(second) + len(third))
    print(file.tell())

# predicted:
# 1. Co znajdzie się w first, second i third?
# Operacja | Wynik     |	Znaki
# read(6)	 | 'Python'  |	6
# read(4)	 | '\nRub'   |	4
# read()	 | 'y\nJava' |	6

# 2. Dlaczego drugi read() nie zaczyna od początku pliku?
# read(6) konsumuje pierwszych sześć znaków. Kolejne read() rozpoczyna od aktualnej pozycji strumienia

# 3. Jaka będzie suma długości trzech stringów?
# 16 = 6 + 4 + 6

# 4. Co zwróci file.tell()?
# 16

