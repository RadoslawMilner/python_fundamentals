# Module 08.3 — File Handling

## EXERCISE 143 — File modes: w, a, r+, a+
# sample.txt: Python

with open('sample.txt', 'r+', encoding='utf-8') as file:
    file.write('Ruby')
    print(file.tell())

    file.seek(0)
    print(repr(file.read()))

# predict:
# 1. Jaka będzie wartość file.tell() bezpośrednio po write()?
# Zwroci: 4. Kursor jest w pozycji 0. Napisanie 4 znaków nadpisuje dotychczasowe 4. Przesuwa kursor

# 2. Co zwróci file.read() po seek(0)?
# Wciaz caly plik: Rubyon

# 3. Czy r+ obcina plik przy otwarciu, tak jak w?
# nie

