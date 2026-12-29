# Module 08.3 — File Handling

## EXERCISE 145 — flush() and buffered writing

with open('sample.txt', 'w', encoding='utf-8') as file:
    file.write('Python')

    print(file.closed)
    print(file.tell())

    file.flush()

    print(file.closed)
    print(file.tell())

with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read()))

# predict
# 1. Co zwróci file.closed przed flush()?
# Boolean: False.

# 2. Co zwróci file.tell() przed flush()?
# 6

# 3. Czy flush() zamyka plik albo zmienia pozycję kursora?
# neither. Wymusza opróżnienie bufora Pythona.

# 4. Jaka będzie zawartość pliku po ponownym otwarciu?
# Python

# 5. Dlaczego Python stosuje buforowanie zapisu zamiast za każdym razem natychmiast przekazywać dane do systemu operacyjnego?
# Powodem jest wydajność oraz fakt iz operacje wejścia/wyjścia (I/O) mają określony koszt.
# Przekazywanie każdej 'x' porcji danych osobno oznaczałoby więcej operacji komunikacji z systemem operacyjnym.

