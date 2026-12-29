# Module 08.3 — File Handling

## EXERCISE 164 — Path.stat() and file metadata

# system POSIX (macOS/Linux); plik data/users.csv istnieje; zawartość pliku to dokładnie: 'Python'; plik nie zawiera końcowego znaku nowej linii.

from pathlib import Path

path = Path('data/users.csv')

metadata = path.stat()

# 1. Jakie wartości zostaną wypisane?
print(metadata.st_size)                                           # 6
print(len(path.read_text(encoding='utf-8')))                      # 6
print(metadata.st_size == len(path.read_text(encoding='utf-8')))  # True
print(path.is_file())                                             # True

# 2. Dlaczego st_size i len(read_text()) mogą zwracać różne wartości?
# A. Bajty ≠ znaki
# |-> W UTF-8: ą zajmuje 2 bajty oraz € zajmuje 3 bajty.
# B. Kodowanie
# |-> Rozmiar pliku na filesystemie jest wyrażony w bajtach. read_text() dekoduje bajty do obiektu str.
# Nie ma więc gwarancji, że liczba bajtów będzie równa liczbie znaków.

# 3. Czy st_size mierzy liczbę znaków, czy liczbę bajtów?
# bajtów

# 4. Czy stat() i read_text() wykonują tę samą kategorię operacji?
# - stat()      | Filesystem metadata operation | Pobiera metadane wpisu
# - read_text() |	File content I/O              | Odczytuje i dekoduje zawartość pliku

