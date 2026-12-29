# Module 08.3 — File Handling

## EXERCISE 153 — Checking filesystem entries

# Załóżmy następującą strukturę:
# project/
# ├── data/
# │   └── sample.txt
# └── README.md

# Uruchamiamy kod z katalogu project/. Wiec zakladamy ze plik istnieje.
from pathlib import Path

path = Path('data/sample.txt')

# Predicted output for:
print(path.exists()) # True
print(path.is_file()) # True
print(path.is_dir()) # False

# 1. Co zwróci path.exists(), jeśli ścieżka wskazuje na istniejący katalog zamiast pliku?
# True

# 2. Czy path.is_file() sprawdza rozszerzenie .txt, czy rzeczywisty typ wpisu w filesystemie?
# sprawdza rzeczywisty typ wpisu w filesystemie

