# Module 08.3 — File Handling

## EXERCISE 162 — Path.resolve() and absolute paths

# Filesystem:
# project/
# └── data/
#     └── users.csv

# curr working dir:
# /home/user/project

from pathlib import Path

path = Path('data/../data/users.csv')

# predict:
print(path.is_absolute())                                          # False
print(path.exists())                                               # True
print(path == Path('data/users.csv'))                              # False
print(path.resolve() == Path('/home/user/project/data/users.csv')) # True
print(path)                                                        # PosixPath('data/../data/users.csv')

# 1. Czy Path automatycznie normalizuje ścieżkę podczas tworzenia obiektu?
# Path() nie normalizuje automatycznie komponentów . i ...
# Path może reprezentować ścieżkę, która nie istnieje w filesystemie. Samo utworzenie obiektu nie wykonuje operacji filesystemowych.

# 2. Dlaczego path == Path('data/users.csv') może zwrócić False, mimo że obie ścieżki wskazują na ten sam plik?
# Porównywane są reprezentacje ścieżek z uwzględnieniem semantyki platformy.
Path('data/../data/users.csv') != Path('data/users.csv')

# 4. Czy resolve() zmienia oryginalny obiekt path?
# Oryginalny path pozostaje bez zmian.
# resolve() zwraca nowy obiekt Path.

