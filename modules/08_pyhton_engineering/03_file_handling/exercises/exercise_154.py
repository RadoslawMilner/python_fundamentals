# Module 08.3 — File Handling

## EXERCISE 154 — Joining paths with /

# pathlib pozwala łączyć ścieżki za pomocą operatora /.

# Nie jest to dzielenie. Path implementuje operator overload (__truediv__), dzięki czemu składnia jest naturalna dla budowania ścieżek.

from pathlib import Path

base = Path('/home/user/project')
data = base / 'data'
file = data / 'sample.txt'

# Przewidź output — bez uruchamiania kodu.
print(data) # home/user/project/data
print(file) # home/user/project/data/sample.txt
print(file.parent) # home/user/project/data
print(file.name) # sample.txt
print(file.is_absolute()) # True

# 1. Czy base / 'data' modyfikuje istniejący obiekt base?
# Nie

# 2. Jaki będzie wynik, jeśli zamiast 'data' użyjemy: base / '/data' (czyli ścieżki absolutnej)?
# wynik: /data

# Absolutny prawy operand zastępuje wcześniejszą ścieżkę. Nie jest do niej doklejany.
# To ważna właściwość operatora / w pathlib.

# example:
base = Path('/home/user/project')

print(base / 'data')
print(base / '/data')
print(base / '/tmp/file.txt')

# Absolutność: w POSIX ścieżka zaczynająca się od / jest absolutna. Nie musi zawierać nazwy katalogu ani pliku.

# 3. Czy łączenie ścieżek w ten sposób sprawdza istnienie katalogów lub plików?
# Nie. Pozwala łączyć ściezki. Wciąz nie odczytuje go i nie sprawdza, czy istnieje.

