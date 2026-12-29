# Module 08.3 — File Handling

## EXERCISE 159 - Filtering files by extension

# Załóżmy, że mamy strukturę:

# project/
# └── data/
#     ├── users.csv
#     ├── orders.csv
#     ├── report.txt
#     ├── config.json
#     └── archive/
#         ├── old_users.csv
#         └── backup.json

from pathlib import Path

data = Path('data')

files = data.rglob('*')

csv_files = [file for file in files if file.suffix == '.csv']

print(csv_files)
print(len(csv_files))

# Predicted output:
# [PosixPath('data/users.csv'), PosixPath('data/orders.csv'), PosixPath('data/archive/old_users.csv')] - remember that the sequence is random
# 3

# 1. Co oznacza wzorzec '*' w rglob('*')?
# * jest wildcardem dopasowującym dowolną nazwę. W połączeniu z rglob() oznacza dopasowanie wszystkich wpisów w katalogu i jego podkatalogach. 
# Istotne: nie oznacza wyłącznie plików.

# 2. Czy rglob('*') zwróci wyłącznie pliki?
# Nie. Zwraca zarówno pliki, jak i katalogi pasujące do wzorca. Dlatego samo rglob('*') nie jest filtrem plików.

# 3. Dlaczego filtrujemy przez file.suffix, zamiast np. file.name.endswith('.csv')?
# Powód: semantyczny i związany z typem obiektu:
# - file jest obiektem Path, więc suffix jest bezpośrednio dostępnym API do odczytu jego suffixu.
# - file.suffix == '.csv' wyraża intencję: sprawdź, czy ścieżka ma suffix .csv.
# - file.name.endswith('.csv') również zadziała, ale wymaga przejścia od obiektu Path do jego nazwy jako stringa, a następnie wykonania operacji tekstowej.
# Nie ma tu jednak istotnej przewagi funkcjonalnej suffix nad endswith(). Obie wersje są poprawne dla tego przypadku.
# Co ważne, żadna z nich nie gwarantuje, że dopasowany wpis jest plikiem. Do tego potrzebne jest osobne file.is_file().

# Zatem suffix jest naturalniejszym wyborem w kodzie operującym na Path, ale nie jest bardziej niezawodnym filtrem.

# 4. Czy po wykonaniu list comprehension możemy ponownie iterować po files i otrzymać te same wyniki?
# Nie. files jest generatorem, czyli iteratorem. Generator nie zwróci ponownie StopIteration jako widocznego wyniku list().
# StopIteration jest sygnałem zakończenia iteratora, który for, list comprehension i inne mechanizmy iteracji obsługują wewnętrznie.
# Aby uzyskać wyniki ponownie, trzeba utworzyć nowy generator:
files = data.rglob('*')

