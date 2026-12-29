# Module 08.3 — File Handling

## EXERCISE 175 — File Handling: Final Review

# EXERCISE 175.1 - File lifecycle

with open('data.txt', 'r', encoding='utf-8') as file:
    content = file.read()

print(file.closed)
print(content)
print(file.read())

# 1. Jaki będzie output?
# True - context manager zamknal blok with, plik zostal zamkniety.
# Python\nRuby\nJava - bezposredni wynik metody read(). kursor byl na poczatku pliku, przeczytal wszystko co bylo w pliku, wlacznie z enterami
# ValueError - zglaszany wyjatek. mechanizm wyjasniony w pytaniu 2

# 2. Która operacja zakończy się wyjątkiem i dlaczego?
# ValueError: I/O operation on closed file.
# - file() — próba wywołania obiektu TextIOWrapper → TypeError.
# - file.read() po zamknięciu → ValueError.

# 3. Czy content pozostanie dostępny po zamknięciu pliku?
# Tak.

# EXERCISE 175.2 - Cursor management

with open('data.txt', 'r', encoding='utf-8') as file:
    print(file.readline()) # Python\n
    print(file.tell())     # 7
    print(file.read())     # Ruby\nJava
    print(file.read())     # nothing
    file.seek(0)
    print(file.readline()) # Python\n

# 1. Jak przesuwa się cursor?
# To naturalna część zachowania strumienia. Wynika to z semantyki operacji odczytu na strumieniu plikowym.
# Odczyt odbywa się w jego aktualnej pozycji, a po kolejnych odczytach danych pozycja zostaje przesunięta.
# predict outputu:

# Python\n
# 7
# Ruby\nJava
# nothing
# Python\n

# 2. Co zwróci drugie read()?
# zwroci pusta przestrzen. poniewaz kursor stoi za Java. Nie ma juz co odczytac z tego pliku

# 3. Co zmieni seek(0)?
# ustawi kursor na poczatku pliku, przed Python\n

# EXERCISE 175.3 - Write modes

with open('data.txt', 'r+', encoding='utf-8') as file:
    file.write('Go')

with open('data.txt', 'w', encoding='utf-8') as file:
    file.write('Go')

# 1. Jaka będzie końcowa zawartość pliku w obu przypadkach?
# dla: r+ : Gothon\nRuby
# dla: w  : Go

# 2. Dlaczego r+ i w dają różne rezultaty?
# poniewaz r+ nie obcina pliku przy otwarciu

# EXERCISE 175.4 - pathlib

from pathlib import Path

source = Path('data/archive/users.csv')
destination = Path('output/users.csv')

new_path = destination.parent / source.name

# 1. Co reprezentuje new_path?
new_path == destination # True

# 2. Czy którakolwiek z tych operacji wymaga istnienia plików lub katalogów?
# nie. to tylko referencje do sciezek. nie musza miec odzwierciedlenia w filesytem

# 3. Czy Path przechowuje informację o rzeczywistym istnieniu pliku?
# Path nie przechowuje informacji o istnieniu pliku.
# Może przeprowadzić zapytanie o jego istnienie, ale wynik nie jest automatycznie zapisywany jako stan obiektu.

# EXERCISE 175.5 - Design review
# Rozważ funkcję przetwarzającą bardzo duży plik tekstowy.
# Program:
# 1. Odczytuje cały plik przez read().
# 2. Wykonuje splitlines().
# 3. Tworzy nową listę zawierającą przefiltrowane linie.
# 4. Łączy listę przez '\n'.join(...).
# 5. Zapisuje wynik do drugiego pliku.

# Pytania:
# 1. Jaki jest główny problem tego podejścia?
# Właściwym rozwiązaniem jest iteracja po pliku. 
# Poniewaz:

# | Metoda            |	Zachowanie	        | Pamięć |
# | read()            |	Jeden string	      | O(n) |
# | readlines()       |	Lista stringów	    | O(n), dodatkowy narzut listy i obiektów |
# | for line in file  |	Iteracja po liniach |	Zwykle O(k), gdzie k oznacza rozmiar aktualnie przetwarzanej linii i buforów |

# 2. Jak zaprojektowałbyś ten proces z wykorzystaniem dotychczas poznanych mechanizmów?
# - nested with;
# - iteracja po liniach;
# - filtrowanie;
# - natychmiastowy zapis;
# - bez akumulowania wyników w dodatkowej liście.
# W tym przypadku nie potrzeba join(), ponieważ przetwarzane sa pojedyncze linie, a nie lista stringów.

# 3. Jakie korzyści daje nested with w takim rozwiązaniu?
# Nested context managers:
# - niezależne zarządzanie lifecycle obu plików;
# - automatyczne zamknięcie obu zasobów również przy wyjątku;
# - uporządkowana kolejność cleanup — LIFO.

# Streaming:
# - brak konieczności przechowywania całego wyniku w pamięci;
# - możliwość przetwarzania plików znacznie większych niż dostępna pamięć operacyjna.

# Nested with samo w sobie nie optymalizuje zużycia pamięci.
# Umożliwia natomiast wygodne połączenie jednoczesnego odczytu i zapisu.
# To iteracja po pliku oraz natychmiastowe zapisywanie odpowiadają za ograniczenie pamięci.