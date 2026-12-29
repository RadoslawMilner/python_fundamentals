# Module 08.3 — File Handling

## EXERCISE 168 — Path.touch()
# - katalog data/ istnieje;
# - sample.txt początkowo nie istnieje;
# - existing.txt istnieje i zawiera Python.

from pathlib import Path

new_file = Path('data/sample.txt')
existing_file = Path('data/existing.txt')

result = new_file.touch()

# 1. Jakie wartości zostaną wypisane?
print(result)
# None
print(new_file.exists())
# True
print(new_file.is_file())
# True
print(new_file.stat().st_size)
# 0

existing_file.touch()

print(existing_file.read_text(encoding='utf-8'))
# Python

try:
    new_file.touch(exist_ok=False)
except FileExistsError:
    print('File already exists')
# File already exists

# 2. Co zwraca touch() po pomyślnym wykonaniu?
# None

# 3. Czy touch() zmienia zawartość istniejącego pliku?
# Nie zmienia jej. touch() nie otwiera pliku w trybie zapisu i nie wykonuje truncation.

# 4. Jaka jest różnica między exist_ok=True i exist_ok=False?
# True	-> Aktualizuje znaczniki czasu, bez wyjątku
# False	-> FileExistsError (jesli plik istnieje)

# 5. Czy touch() utworzy również brakujący katalog nadrzędny data/?
# touch() nie tworzy brakujących katalogów.

