# Module 08.3 — File Handling

## EXERCISE 151 — Reading a file with the wrong encoding
# Mamy plik zapisany jako UTF-8:
with open('sample.txt', 'w', encoding='utf-8') as file:
    file.write('Python ą')

# Następnie odczytujemy go z użyciem ASCII:
with open('sample.txt', 'r', encoding='ascii') as file:
    content = file.read()

print(content)
# output: UnicodeDecodeError: 'ascii' codec can't decode byte 0xc4 in position 7: ordinal not in range(128)

# 1. Czy read() zwróci tekst?
# Nie. read() rozpocznie odczyt, ale nie zakończy go poprawnie.
# Podczas dekodowania napotka bajty reprezentujące 'ą', których ASCII nie potrafi zdekodować.

# 2. Czy wystąpi wyjątek? Jeśli tak, jaki?
# UnicodeDecodeError — problem z konwersją bytes → str.
# Tutaj czytamy plik, więc wykonujemy decoding.

# 3. Czy plik zostanie zamknięty mimo wyjątku?
# Tak. Wyjątek propaguje się poza blok with, ale zanim to nastąpi, Python wywołuje __exit__() context managera. W przypadku pliku powoduje to jego zamknięcie.

