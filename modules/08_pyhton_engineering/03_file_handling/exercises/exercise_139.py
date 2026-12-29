# Module 08.3 — File Handling

## EXERCISE 139 — readline() vs readlines()
# same file

with open('sample.txt', 'r', encoding='utf-8') as file:
    first = file.readline()
    remaining = file.readlines()

    print(repr(first))
    print(repr(remaining))
    print(len(first))
    print(len(remaining))
    print(file.tell())

# predicted:
# 1. Co znajdzie się w first?
# Python\n

# 2. Co znajdzie się w remaining?
# ['Ruby\n', 'Java']

# 3. Ile znaków ma first?
# 7

# 4. Co zwróci len(remaining) — liczbę znaków czy liczbę elementów?
# 2 - liczbę elementów

# 5. Jaka będzie pozycja kursora po wykonaniu wszystkich operacji?
# 16. readlines() odczytuje wszystkie pozostałe linie aż do EOF. W konsekwencji przesuwa kursor na koniec pliku

