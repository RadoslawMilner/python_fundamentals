# Module 08.3 — File Handling

## EXERCISE 157 — rename() vs replace()
# Obie metody pozwalają zmienić nazwę pliku lub przenieść go do innej lokalizacji.

from pathlib import Path

source = Path('data/sample.txt')
target = Path('archive/sample.txt')

source.rename(target)

# Założenia:
# - source istnieje.
# - target również istnieje.
# - Obie ścieżki znajdują się na tym samym filesystemie.

# 1. Czy operacja zakończy się sukcesem?
# for linux/mac: both cases case: should return: PosixPath('archive/sample.txt')
# for windows: both cases case: should return: WindowsPath('archive/sample.txt')

# 2. Co stanie się z pierwotnym plikiem target?
# for any os: both cases case: it is overwritten with source.

# IMPORTANT: nie jest to scalanie zawartości ani kopiowanie danych. To operacja zmiany wpisu filesystemu.

# 3. Czy source nadal będzie istniał?
# Nie. Po udanym rename() lub replace():
source.exists()  # False
target.exists()  # True

# Plik zostaje przeniesiony pod nową ścieżkę. Nie powstaje druga kopia.

# 4. Czy rename() i replace() mają identyczne zachowanie na Linux/macOS i Windows?
# - rename() — zachowanie przy istniejącym celu różni się między Unix i Windows.
# - replace() — Python dokumentuje zastąpienie istniejącego celu niezależnie od systemu.
# Nie oznacza to jednak, że wszystkie aspekty operacji są identyczne. Nadal obowiązują ograniczenia filesystemu, uprawnienia i warunki systemowe.

# Wybór metody powinien wynikać z oczekiwanej semantyki:
# - rename() -> Zmiana nazwy / przeniesienie bez celowego zastępowania istniejącego celu na Windows
# - replace() -> Zastąpienie istniejącego celu	

# Warto pamiętać, że rename() na Unix może zastąpić istniejący plik, więc nie jest uniwersalnym mechanizmem ochrony przed nadpisaniem.

