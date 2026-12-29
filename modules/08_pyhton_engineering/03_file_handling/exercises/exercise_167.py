# Module 08.3 — File Handling

## EXERCISE 167 — Path.open() vs open()

# - data/sample.txt zawiera Python;
# - plik istnieje;
# - kod wykonuje się w katalogu project.

from pathlib import Path

path = Path('data/sample.txt')

with open(path, 'r', encoding='utf-8') as file1:
    content1 = file1.read()

with path.open('r', encoding='utf-8') as file2:
    content2 = file2.read()

# 1. Jakie wartości zostaną wypisane?
print(content1 == content2) # True
print(type(file1).__name__) # TextIOWrapper
print(type(file2).__name__) # TextIOWrapper
print(file1.closed) # True
print(file2.closed) # True
print(path.exists()) # True

# TextIOWrapper to klasa obiektu tekstowego, który obsługuje m.in. kodowanie i dekodowanie danych oraz operacje tekstowe.

# 2. Czy open() akceptuje obiekt Path, czy wyłącznie string?
# Oba: string, jak i obiekty implementujące protokół os.PathLike, w tym pathlib.Path.

# 3. Czy Path.open() zwraca inny rodzaj obiektu plikowego niż open()?
# Nie. W obu przypadkach otrzymujemy obiekt TextIOWrapper dla otwierania tekstowego.

# 4. Dlaczego oba obiekty plikowe są zamknięte w momencie wykonywania print()?
# Po opuszczeniu bloku with kontekst manager zamyka plik

