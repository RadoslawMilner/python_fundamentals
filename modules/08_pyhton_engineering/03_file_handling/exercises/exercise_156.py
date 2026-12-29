# Module 08.3 — File Handling

## EXERCISE 156 — Removing files and directories

# pathlib udostępnia dwie metody usuwania:
# - Path.unlink() — usuwa plik.
# - Path.rmdir() — usuwa katalog, ale tylko wtedy, gdy jest pusty.

from pathlib import Path

file = Path('data/sample.txt')
directory = Path('data/reports')

file.unlink()
directory.rmdir()

# predict:
# obie metody nic nie zwracaja. powoduja zmiany:
# - file.unlink() - will remove that file (sample)
# - directory.rmdir() will remove that directory

# 1. Co się stanie, jeśli sample.txt nie istnieje?
# Default: file.unlink(missing_ok=False) -> Jeżeli plik nie istnieje, wystąpi: FileNotFoundError
# Metoda nie zwraca wartości — po udanym usunięciu zwraca None.

# 2. Co się stanie, jeśli reports/ zawiera plik report.txt?
# Na systemach POSIX typowym konkretnym wyjątkiem jest: OSError: [Errno 39] Directory not empty

# OSError jest klasą bazową dla wielu wyjątków związanych z operacjami systemowymi.
# Nie otrzymasz False ani cichego pominięcia operacji.

# 3. Czy unlink() może usunąć katalog?
# Nie. Jeżeli ścieżka wskazuje na katalog, unlink() zgłasza: IsADirectoryError

# IMRPOTANT !!! hierarchia wyjątków

# OSError
# ├── FileNotFoundError
# ├── IsADirectoryError
# └── NotADirectoryError

# IMRPOTANT -> Path.unlink() może usuwać również symbolic linki.

# Jeśli symlink wskazuje na katalog, unlink() usuwa sam link, a nie katalog docelowy.

# IMRPOTANT: operowanie na ścieżkach nie zawsze oznacza operowanie bezpośrednio na docelowym obiekcie.

