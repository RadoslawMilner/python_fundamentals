# Module 08.3 — File Handling

## EXERCISE 144 — r+ vs a+
# sample.txt: Python

with open('sample.txt', 'a+', encoding='utf-8') as file:
    print(file.tell()) # 6

    file.seek(0)
    print(repr(file.read()))

    print(file.tell())

    file.seek(0)
    file.write('Ruby')

    print(file.tell())

with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read()))

# predict:
# Co zwróci pierwsze file.tell()?
# Zatem kursor powinien byc na 6. 

# Co zwróci file.read() po seek(0)?
# seek(0) działa normalnie dla odczytu. Możesz więc odczytać całą zawartość pliku.
# 'Python'

# Co zwróci file.tell() po write('Ruby')?
# W trybie append zapis następuje na końcu pliku, niezależnie od wcześniejszego seek(0).
# - Początkowy rozmiar: 6 znaków.
# - Zapis: 4 znaki.
# - Nowa pozycja: 10.

# Jaka będzie końcowa zawartość pliku?
# PythonRuby

