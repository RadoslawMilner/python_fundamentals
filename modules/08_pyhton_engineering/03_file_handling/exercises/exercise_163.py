# Module 08.3 — File Handling

## EXERCISE 163 — Path.samefile()
# Filesystem:

# project/
# └── data/
#     └── users.csv

# Current working directory: /home/user/project.

from pathlib import Path

path1 = Path('data/users.csv')
path2 = Path('data/../data/users.csv')
path3 = Path('data/missing.csv')

# 1. Jakie wartości zostaną wypisane?
print(path1 == path2)         # False
print(path1.samefile(path2))  # True

print(path1 == path3)         # False
print(path1.samefile(path3))  # Traceback (most recent call last):
  # ...
# FileNotFoundError: [Errno 2] No such file or directory: 'data/missing.csv'

# 2. Czy samefile() wymaga, aby wskazywane ścieżki istniały?
# Tak. samefile() wymaga, aby obie ścieżki wskazywały na istniejące obiekty filesystemu.
# W przeciwnym wypadku metoda może zgłosić OSError, jeśli którejkolwiek ze ścieżek nie można ustalić.

# 3. Czy samefile() porównuje tekstową reprezentację ścieżek, czy tożsamość obiektów filesystemu?
# Porównuje tożsamość obiektów filesystemu, a nie tekstową reprezentację ścieżek. W praktyce Python wykorzystuje mechanizm os.path.samefile().
# Na systemach POSIX porównanie opiera się na identyfikatorach urządzenia i inode (st_dev, st_ino).
# Dlatego dwie różne ścieżki mogą wskazywać na ten sam plik.
# Przykładowo:
# - ścieżki zawierające ..;
# - ścieżki prowadzące przez symlinki;
# - hard linki.

# 4. Jakiego wyjątku możemy się spodziewać przy porównywaniu istniejącej ścieżki z nieistniejącą?
# FileNotFoundError exception (To podklasa OSError) occurs if EITHER no such file/dir.

