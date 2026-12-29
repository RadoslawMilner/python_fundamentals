# Module 08.3 — File Handling

## EXERCISE 160 — Path.is_file() vs Path.is_dir()

# Filesystem:
# project/
# └── data/
#     ├── users.csv
#     ├── report.txt
#     └── archive/
#         └── old_users.csv

from pathlib import Path

data = Path('data')

for path in data.rglob('*'):
    if path.is_file():
        print(path.name, 'FILE')
    elif path.is_dir():
        print(path.name, 'DIR')

# 1. Jakie wpisy zostaną wypisane?
# users.csv, FILE
# report.txt, FILE
# old_users.csv, FILE
# archive, DIR

# 2. Czy is_file() i is_dir() sprawdzają nazwę, czy rzeczywisty typ wpisu w filesystemie?
# Sprawdzają rzeczywisty typ wpisu w filesystemie, a nie jego nazwę czy rozszerzenie.
# Path('archive.csv').is_dir() może zwrócić True, jeśli archive.csv jest katalogiem.

# 3. Czy katalog archive zostanie wypisany przed czy po old_users.csv? Czy możemy zagwarantować kolejność?
# glob() i rglob() nie gwarantują kolejności wyników. Możemy ją ustalić przez sorted()

# for path in data.rglob('*'): -> for path in sorted(data.rglob('*')):
# ...

