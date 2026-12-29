# Module 08.3 — File Handling

## EXERCISE 135 — write()
with open("sample.txt", "w", encoding="utf-8") as file:
    result = file.write("Python")

    print(result)
    print(file.tell())

with open("sample.txt", "r", encoding="utf-8") as file:
    print(repr(file.read()))

# predicted:
# 1. Co zwróci write()?
# file.write() zwraca liczbę zapisanych znaków, a nie bajtów, w trybie tekstowym.
# 6

# 2. Co zwróci file.tell() bezpośrednio po zapisie?
# write() przesuwa pozycję strumienia za zapisane dane. Nie pozostawia kursora na początku pliku.

# Po zapisaniu "Python":
print(file.tell())  # 6

# 3. Co zostanie odczytane z pliku?
# Python

# - write() — zapisuje dane i przesuwa pozycję strumienia.
# - tell() — zwraca aktualną pozycję.
# - seek() — zmienia pozycję strumienia.
# W trybie tekstowym tell() zwraca pozycję strumienia, która nie zawsze jest zwykłym indeksem znakowym ani offsetem bajtowym.

