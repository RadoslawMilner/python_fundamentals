# Module 08.3 — File Handling

## EXERCISE 155 — Creating directories with mkdir()

# Path.mkdir() tworzy katalog w filesystemie.

# parametry:
# - parents=False — domyślnie nie tworzy brakujących katalogów nadrzędnych.
# - exist_ok=False — domyślnie zgłasza FileExistsError, jeśli katalog już istnieje.

# Przykład:
from pathlib import Path

path = Path('project/data/reports')

path.mkdir(parents=True, exist_ok=True)

print(path.exists())
print(path.is_dir())

# Załóżmy, że początkowo istnieje tylko katalog project/, a data/ i reports/ jeszcze nie istnieją.

# Przewidź output — bez uruchamiania kodu.
# True
# True

# 1. Co się stanie, jeśli usuniemy parents=True?
# mkdir(parents=True, exist_ok=True) tworzy brakującą strukturę katalogów:
# project/
# └── data/
#     └── reports/

# └── parents=False -> FileNotFoundError -> Python próbuje utworzyć tylko ostatni katalog, bez tworzenia brakujących katalogów nadrzędnych.

# 2. Co się stanie, jeśli usuniemy exist_ok=True i katalog reports/ już istnieje?
# └── exist_ok=False -> FileExistsError

# exist_ok=True toleruje istniejący katalog. Nie oznacza, że operacja ignoruje wszystkie błędy filesystemu.

# 3. Czy mkdir() tworzy również plik, jeśli ścieżka kończy się nazwą z rozszerzeniem .txt?
# Nie. Utworzy katalog o nazwie report.txt, a nie plik tekstowy.
# Rozszerzenie jest tylko częścią nazwy. Filesystem nie interpretuje .txt jako instrukcji utworzenia pliku.

