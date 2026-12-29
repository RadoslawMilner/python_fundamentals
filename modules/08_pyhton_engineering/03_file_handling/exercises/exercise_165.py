# Module 08.3 — File Handling

## EXERCISE 165 - Path.read_text() and Path.write_text()

# data/ istnieje ; users.txt początkowo zawiera Ruby ; Używamy UTF-8.

from pathlib import Path

path = Path('data/users.txt')

result = path.write_text('Python\ną', encoding='utf-8')

# 1. Jakie wartości zostaną wypisane?
print(result)                               # 8
print(path.stat().st_size)                  # 9

content = path.read_text(encoding='utf-8')

print(repr(content))                        # Python\ną
print(len(content))                         # 8
print(len(content.encode('utf-8')))         # 9

# 2. Dlaczego result nie będzie równy path.stat().st_size?
# - write_text() zwraca liczbę zapisanych znaków.
# - stat().st_size zwraca rozmiar pliku w bajtach.

# 3. Czy write_text() dopisuje tekst do istniejącej zawartości, czy ją zastępuje?
# write_text() zastępuje istniejącą zawartość pliku. Nie jest to odpowiednik trybu a (append).

# 4. Czy read_text() zwraca str, czy bytes?
# str

