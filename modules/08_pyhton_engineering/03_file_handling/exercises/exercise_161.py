# Module 08.3 — File Handling

## EXERCISE 161 — Path.iterdir() vs Path.glob()

# Filesystem:
# project/
# └── data/
#     ├── users.csv
#     ├── report.txt
#     ├── archive/
#     │   └── old_users.csv
#     └── backup/
#         └── backup.csv

from pathlib import Path

data = Path('data')

print(list(data.iterdir()))
print(list(data.glob('*.csv')))
print(list(data.glob('*/*.csv')))

# 1. Co zwróci iterdir()? Czy przechodzi rekurencyjnie przez podkatalogi?
# [PosixPath('data/users.csv'), PosixPath('data/report.txt'), PosixPath('data/archive'), PosixPath('data/backup')]

# iterdir() zwraca bezpośrednie dzieci katalogu, czyli wpisy znajdujące się dokładnie jeden poziom niżej -> Nie przechodzi rekurencyjnie przez podkatalogi.
# Zatem, bez rekursji.

# 2. Które pliki dopasuje glob('*.csv')?
# tylko: users.csv
# * w tym wzorcu dopasowuje nazwy bezpośrednio w katalogu data. Nie przechodzi do jego podkatalogów.

# 3. Co oznacza wzorzec '*/*.csv' i które pliki dopasuje?
# *       /       *.csv
# │               │
# │               └── nazwa kończąca się na .csv
# └── nazwa jednego katalogu

# Czyli:
# data/archive/old_users.csv
# data/backup/backup.csv
# Nie zostanie dopasowany data/users.csv, ponieważ znajduje się bezpośrednio w data, a wzorzec wymaga jeszcze jednego poziomu katalogów.

# 4. Jaka jest zasadnicza różnica między iterdir() a glob()?
# glob() przyjmuje argumenty a iterdir() co moze zawezic pozadany result

