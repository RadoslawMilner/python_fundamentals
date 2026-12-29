# Module 08.3 — File Handling

## EXERCISE 147 — buffering=0
# no sample file this time

with open('sample.bin', 'wb', buffering=0) as file:
    print(file.write(b'Python'))
    print(file.tell())

    print(file.write(b'Ruby'))
    print(file.tell())

    print(file.closed)

print(file.closed)

# 1. Co zwrócą oba wywołania write()?
# 6
# 4

# 2. Jakie będą wartości tell()?
# 6
# 10

# 3. Jakie będą wartości closed?
# False
# True

# 4. Dlaczego write() w trybie binarnym przyjmuje bytes, a nie str?
# Ponieważ te typy reprezentują różne rzeczy:
# - str reprezentuje tekst, czyli ciąg znaków Unicode.
# - bytes reprezentuje sekwencję bajtów, czyli wartości z zakresu 0–255.
# To różne reprezentacje danych.

