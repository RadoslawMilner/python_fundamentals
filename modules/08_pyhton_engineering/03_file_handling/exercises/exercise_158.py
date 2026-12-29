# Module 08.3 — File Handling

## EXERCISE 158 — glob() and rglob()
# pathlib pozwala wyszukiwać pliki i katalogi według wzorców (patterns).

# Dwie podstawowe metody:
# - glob(pattern) — wyszukuje elementy pasujące do wzorca bez rekurencyjnego przeszukiwania podkatalogów, chyba że wzorzec zawiera **.
# - rglob(pattern) — rekurencyjnie przeszukuje katalog i jego podkatalogi.
# Załóżmy następującą strukturę:

# project/
# ├── data/
# │   ├── users.csv
# │   ├── orders.csv
# │   ├── report.txt
# │   └── archive/
# │       ├── old_users.csv
# │       └── old_orders.csv
# └── README.md

from pathlib import Path

data = Path('data')

print(list(data.glob('*.csv')))
print(list(data.rglob('*.csv')))
print(list(data.glob('*.txt')))

# predicted output:
# [PosixPath('data/users.csv'), PosixPath('data/orders.csv')]

# [PosixPath('data/users.csv'), PosixPath('data/orders.csv'), PosixPath('data/archive/old_users.csv'), PosixPath('data/archive/old_orders.csv')]

# [PosixPath('data/report.txt')]

# 1. Dlaczego pierwsze glob() nie zwraca plików z archive/?
# because it does not perform a recursive search of subdirectories

# 2. Dlaczego rglob() zwraca wszystkie pliki CSV?
# because it does perform a recursive search of subdirectories

# 3. Czy glob() i rglob() zwracają listę, czy iterator?
# metody zwracają generator obiektów Path (w aktualnym API pathlib).

# Dopiero iteracja konsumuje generator:
files = list(data.glob('*.csv'))
# W drugim przypadku materializujemy wszystkie wyniki w liście.
# To kolejny przykład lazy evaluation, które poznaliśmy w Module 07.

# 4. Czy kolejność zwracanych elementów jest gwarantowana?
# Nope. it is not. no particular order. it seems that using sorted is recommended

# IMPORTANT:
# - glob() — dostarcza wyniki bez gwarancji kolejności;
# - sorted() — materializuje wyniki i sortuje je według porządku ścieżek.

# IMPORTANT: * i ** :
# *.csv -> Pliki CSV w bieżącym katalogu
# **/*.csv -> Pliki CSV w bieżącym katalogu i podkatalogach
# rglob('*.csv') -> Rekurencyjne wyszukiwanie plików CSV

# Współczesne pathlib pozwala więc uzyskać rekurencyjne wyszukiwanie również przez glob('**/*.csv').

