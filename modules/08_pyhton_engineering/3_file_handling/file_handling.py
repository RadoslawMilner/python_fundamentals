# Module 08.3 — File Handling

## EXERCISE 121 — File lifecycle
with open("sample.txt", "w", encoding="utf-8") as file:
    print(file.closed)
    file.write("Hello Python")

print(file.closed)

# predict:
# 1. Co zwróci file.closed wewnątrz bloku?
# closed jest atrybutem obiektu pliku, a nie metodą. Dlatego nie znajdziesz go jako closed().
# zwracan boolean
# wewnatrz bloku zwroci false. poniewaz close pliku nastepuja po zakonczeniu boku with

# 2. Co zwróci po opuszczeniu bloku?
# boolean true

# 3. Czy zmienna file nadal istnieje po zakończeniu with?
# Python nie tworzy osobnego scope dla instrukcji with. Zmienna przypisana w bloku pozostaje dostępna po jego zakończeniu.
print(type(file))   # <class '_io.TextIOWrapper'>
# Masz nadal referencję do obiektu pliku, ale zasób jest zamknięty.

# 4. Czy istnienie zmiennej file oznacza, że plik pozostaje otwarty?
# nie

## EXERCISE 122 — File modes
open("sample.txt", "r")
# operacja sie powiedzie poniewaz plik juz istnieje.

open("sample.txt", "w")
# operacja sie powiedzie. plik zostanie nadpisany poniewaz juz istnieje.

open("sample.txt", "a")
# operacja sie powiedzie. zostanie dopisane ządanie do pliku, poniewaz juz istnieje.

open("sample.txt", "x")
# operacja sie nie powiedzie. powinien pojawic sie wyjatek, jesli bedzie to w bloku with

# IMPORTANT !!! FileExistsError nie wynika z użycia with. Wystąpi już podczas wywołania open().

## EXERCISE 123 — Read operations
# Załóżmy, że plik zawiera:
'Python\nRuby\nJava\n'
# czytane:
"""
Python
Ruby
Java
"""

# Poznaj trzy metody:
# Method      |	Zachowanie
# read()      |	Odczytuje całą zawartość lub określoną liczbę znaków
# readline()  |	Odczytuje jedną linię
# readlines() |	Zwraca listę wszystkich linii

with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.read(6))       # Python - file pointer now stands BEFORE \n . read(6) nie przesunął kursora za znak końca linii.
    print(file.readline())    # Ruby - Odczytuje pozostałą część bieżącej linii, łącznie ze znakiem końca linii \n.
    print(file.readlines())

# output:
# Python
#
# ['Ruby\n', 'Java\n']

## EXERCISE 124 — seek() and tell()
# predicted output:
# 124.1 - tell()
with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.tell()) # 0
    print(file.read(6)) # Python
    print(file.tell()) # 6

# 124.2 - seek()
with open("sample.txt", "r", encoding="utf-8") as file:
    file.seek(7) # 7
    print(file.readline()) # Ruby

# 124.3 - seek()
with open("sample.txt", "r", encoding="utf-8") as file:
    file.read(6) # Python
    file.seek(0) # 0
    print(file.readline()) # Python

# Remember: seek() does not shift BY x characters. This moves the cursor to position x among the characters. And returns that new positon

## EXERCISE 125 — Iterating over files
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line)

# Cały plik ładowany przed iteracją?	Nie
# Kursor przesuwa się podczas iteracji?	Tak
# Kursor po zakończeniu pętli?	EOF
# Druga pętla odczyta dane ponownie?	Nie
# Jak rozpocząć ponownie?	file.seek(0)

## EXERCISE 126 — read() vs readlines() vs iteration - konsekwencje wyboru metody.
# Jest sobie plik zawierający 10 GB danych tekstowych.
# Które rozwiązanie wybierzesz i dlaczego?

# A:
with open("large.txt", "r", encoding="utf-8") as file:
    data = file.read()
# B:
with open("large.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
# C:
with open("large.txt", "r", encoding="utf-8") as file:
    for line in file:
        process(line)

# - read() — potrzebujesz całej zawartości jako jednego ciągu znaków.
# - readlines() — potrzebujesz listy linii, np. do wielokrotnego indeksowania.
# - Iteracja — potrzebujesz przetwarzać dane sekwencyjnie, bez ładowania całości do pamięci.

# Jeszcze jedna istotna rzecz: jeżeli process(line) przechowuje wszystkie linie w innej liście, to tracisz korzyść pamięciową iteracji.

## EXERCISE 127 — readline() i puste linie
# Plik sample.txt:
"""
Python

Ruby
Java
"""

with open("sample.txt", "r", encoding="utf-8") as file:
    first = file.readline()
    second = file.readline()
    third = file.readline()

    print(repr(first))
    print(repr(second))
    print(repr(third))

# predict output:
# 1. Co zwróci każde readline()?
# 'Python\n'
# '\n'
# 'Ruby\n'

# 2. Czy pusta linia oznacza "", czy "\n"?
# "\n"

# 3. Dlaczego tutaj repr(), zamiast zwykłego print()?
# Aby odróżnić:
""
# od:
"\n"
# Zwykły print() nie pozwala łatwo dostrzec tej różnicy. repr() ją ujawnia.

## EXERCISE 128 — strip(), rstrip() i splitlines()
line = "  Python\n"

print(repr(line.strip()))
print(repr(line.rstrip()))
print(line.splitlines())

# '\n' is a whitespace

# 'Python'
# '  Python'
# ['  Python']

# jaka jest różnica między strip() i rstrip()?
# strip usuwa z przodu i na koncu stringa whitespace.
# rstrip usuwa na koncu stringa whitespace.

## EXERCISE 129 — strip(chars)
value = "www.example.com"

print(value.strip("w.com"))
print(value.lstrip("w"))
print(value.rstrip(".com"))

# predicted output:
# example
# .example.com
# www.example 

## EXERCISE 130 — write()
with open("sample.txt", "w", encoding="utf-8") as file:
    result = file.write("Python")

    print(result)
    print(file.tell())

with open("sample.txt", "r", encoding="utf-8") as file:
    print(repr(file.read()))

# predicted:
# 1. Co zwróci write()?
# file.write() zwraca liczbę zapisanych znaków, a nie bajtów, w trybie tekstowym.
# 6

# 2. Co zwróci file.tell() bezpośrednio po zapisie?
# write() przesuwa pozycję strumienia za zapisane dane. Nie pozostawia kursora na początku pliku.

# Po zapisaniu "Python":
print(file.tell())  # 6

# 3. Co zostanie odczytane z pliku?
# Python

# - write() — zapisuje dane i przesuwa pozycję strumienia.
# - tell() — zwraca aktualną pozycję.
# - seek() — zmienia pozycję strumienia.
# W trybie tekstowym tell() zwraca pozycję strumienia, która nie zawsze jest zwykłym indeksem znakowym ani offsetem bajtowym.

## EXERCISE 131 — writelines()
lines = ["Python", "Ruby", "Java"]

with open("sample.txt", "w", encoding="utf-8") as file:
    result = file.writelines(lines)

    print(result)
    print(file.tell())

with open("sample.txt", "r", encoding="utf-8") as file:
    print(repr(file.read()))

# 1. Co zwróci writelines()?
# writelines() nie zwraca liczby zapisanych znaków ani bajtów. - None

# 2. Jaka będzie pozycja strumienia po zapisie?
# 14
# writelines() nie dodaje automatycznie separatorów linii. Zapisuje kolejne elementy iterable dokładnie w takiej postaci, w jakiej zostały przekazane.

# 3. Jak będzie wyglądała zawartość pliku?
# PythonRubyJava

## EXERCISE 132 — write() vs writelines() + newline handling
lines = ['Python', 'Ruby', 'Java']

with open('sample.txt', 'w',  encoding='utf-8') as file:
    file.write('\n'.join(lines))

with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read()))
    len(repr(file.read()))

# predicted:
# 1. Jaka będzie zawartość pliku?
# Python\nRuby\nJava

# 2. Czy ostatni element (Java) będzie zakończony znakiem \n?
# nie

# 3. Ile wyniesie len() zapisanego tekstu?
# 16

## EXERCISE 133 — read(size) and cursor position
# Załóżmy, że sample.txt zawiera:
# Python
# Ruby
# Java

with open('sample.txt', 'r', encoding='utf-8') as file:
    first = file.read(6)
    second = file.read(4)
    third = file.read()

    print(repr(first))
    print(repr(second))
    print(repr(third))

    print(len(first) + len(second) + len(third))
    print(file.tell())

# predicted:
# 1. Co znajdzie się w first, second i third?
# Operacja | Wynik     |	Znaki
# read(6)	 | 'Python'  |	6
# read(4)	 | '\nRub'   |	4
# read()	 | 'y\nJava' |	6

# 2. Dlaczego drugi read() nie zaczyna od początku pliku?
# read(6) konsumuje pierwszych sześć znaków. Kolejne read() rozpoczyna od aktualnej pozycji strumienia

# 3. Jaka będzie suma długości trzech stringów?
# 16 = 6 + 4 + 6

# 4. Co zwróci file.tell()?
# 16

## EXERCISE 134 — readline() vs readlines()
# same file

with open('sample.txt', 'r', encoding='utf-8') as file:
    first = file.readline()
    remaining = file.readlines()

    print(repr(first))
    print(repr(remaining))
    print(len(first))
    print(len(remaining))
    print(file.tell())

# predicted:
# 1. Co znajdzie się w first?
# Python\n

# 2. Co znajdzie się w remaining?
# ['Ruby\n', 'Java']

# 3. Ile znaków ma first?
# 7

# 4. Co zwróci len(remaining) — liczbę znaków czy liczbę elementów?
# 2 - liczbę elementów

# 5. Jaka będzie pozycja kursora po wykonaniu wszystkich operacji?
# 16. readlines() odczytuje wszystkie pozostałe linie aż do EOF. W konsekwencji przesuwa kursor na koniec pliku

## EXERCISE 135 — seek() with partial reads
# same file

with open('sample.txt', 'r', encoding='utf-8') as file:
    first = file.read(6)
    position_1 = file.tell()

    file.seek(0)
    second = file.readline()
    position_2 = file.tell()

    third = file.read(4)
    position_3 = file.tell()

    print(repr(first))
    print(position_1)

    print(repr(second))
    print(position_2)

    print(repr(third))
    print(position_3)

# predict:
# 1. Jakie wartości znajdą się w first, second i third?
# first: Python
# second: Python\n
# third: Ruby

# 2. Jakie będą wartości position_1, position_2 i position_3?
# position_1: 6
# position_2: 7
# position_3: 11

# 3. Dlaczego position_2 nie wynosi 6, skoro second zawiera tylko sześć liter?
# poniewaz ponad 6 liter zawiera równiez koniec lini - \n, ktory jest 7-mym znakiem.

## EXERCISE 136 — File iteration vs readlines()
# same file

with open('sample.txt', 'r', encoding='utf-8') as file:
    for line in file:
        print(repr(line))

    print(file.tell())

    file.seek(0)

    print(repr(next(file)))
    print(repr(next(file)))

    print(file.tell())

# predict:
# 1. Jakie będą trzy linie wydrukowane przez pierwszą pętlę?
# Python\n
# Ruby\n
# Java

# 2. Jaka będzie pozycja kursora po zakończeniu pętli?
# 16

# 3. Co zwrócą dwa wywołania next(file) po seek(0)?
# seek(0)
# Ustawia pozycję strumienia na początku pliku. Nie oznacza to kontynuowania poprzedniego odczytu.
next(file)  # 'Python\n'
next(file)  # 'Ruby\n'

# 4. Jaka będzie pozycja kursora po drugim next()?
file.tell()  # 12

## EXERCISE 137 — write() and file cursor positioning
with open('sample.txt', 'w', encoding='utf-8') as file:
    file.write("Python")
    file.seek(0)
    file.write("Ruby")

with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read()))

# predict:
# - Końcowa zawartość: 'Rubyon'.
# - seek(0) nie usuwa zawartości. Przesuwa kursor.
# - Krótszy zapis nadpisuje tylko odpowiednią część istniejącej zawartości. Pozostałe dane zostają.

# seek() — określa, gdzie nastąpi następny odczyt lub zapis.
# write() — zapisuje od aktualnej pozycji, zastępując istniejące dane w tym zakresie.
# tryb: w — obcina plik przy otwarciu.
# tryb: r+ — pozwala zapisywać bez początkowego obcinania pliku.

## EXERCISE 138 — File modes: w, a, r+, a+
# sample.txt: Python

with open('sample.txt', 'r+', encoding='utf-8') as file:
    file.write('Ruby')
    print(file.tell())

    file.seek(0)
    print(repr(file.read()))

# predict:
# 1. Jaka będzie wartość file.tell() bezpośrednio po write()?
# Zwroci: 4. Kursor jest w pozycji 0. Napisanie 4 znaków nadpisuje dotychczasowe 4. Przesuwa kursor

# 2. Co zwróci file.read() po seek(0)?
# Wciaz caly plik: Rubyon

# 3. Czy r+ obcina plik przy otwarciu, tak jak w?
# nie

## EXERCISE 139 — r+ vs a+
# sample.txt: Python

with open('sample.txt', 'a+', encoding='utf-8') as file:
    print(file.tell()) # 6

    file.seek(0)
    print(repr(file.read()))

    print(file.tell())

    file.seek(0)
    file.write('Ruby')

    print(file.tell())

with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read()))

# predict:
# Co zwróci pierwsze file.tell()?
# Zatem kursor powinien byc na 6. 

# Co zwróci file.read() po seek(0)?
# seek(0) działa normalnie dla odczytu. Możesz więc odczytać całą zawartość pliku.
# 'Python'

# Co zwróci file.tell() po write('Ruby')?
# W trybie append zapis następuje na końcu pliku, niezależnie od wcześniejszego seek(0).
# - Początkowy rozmiar: 6 znaków.
# - Zapis: 4 znaki.
# - Nowa pozycja: 10.

# Jaka będzie końcowa zawartość pliku?
# PythonRuby

## EXERCISE 140 — flush() and buffered writing

with open('sample.txt', 'w', encoding='utf-8') as file:
    file.write('Python')

    print(file.closed)
    print(file.tell())

    file.flush()

    print(file.closed)
    print(file.tell())

with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read()))

# predict
# 1. Co zwróci file.closed przed flush()?
# Boolean: False.

# 2. Co zwróci file.tell() przed flush()?
# 6

# 3. Czy flush() zamyka plik albo zmienia pozycję kursora?
# neither. Wymusza opróżnienie bufora Pythona.

# 4. Jaka będzie zawartość pliku po ponownym otwarciu?
# Python

# 5. Dlaczego Python stosuje buforowanie zapisu zamiast za każdym razem natychmiast przekazywać dane do systemu operacyjnego?
# Powodem jest wydajność oraz fakt iz operacje wejścia/wyjścia (I/O) mają określony koszt.
# Przekazywanie każdej 'x' porcji danych osobno oznaczałoby więcej operacji komunikacji z systemem operacyjnym.

## EXERCISE 141 — open() and the buffering parameter
# no sample file this time

with open('sample.txt', 'w', buffering=1, encoding='utf-8') as file:
    file.write('Python')

    print(file.tell())

    file.write('\n')

    print(file.tell())

    file.write('Ruby')

    print(file.tell())

    print(file.closed)

print(file.closed)

# Operacja        |	Kursor (tell()) |	Zdarzenie
# write('Python') |	6	              | Brak znaku nowej linii, bufor nie jest opróżniany
# write('\n')	    | 7	              | Line buffering powoduje flush()
# write('Ruby')	  | 11	            | Brak znaku nowej linii, zapis pozostaje w buforze
# Wyjście z with	| —	              | Zamknięcie pliku i opróżnienie bufora

# Stan pliku:
# - Wewnątrz with: file.closed == False.
# - Po with: file.closed == True.

# file.tell() i stan bufora opisują dwie różne rzeczy.
# - tell() informuje o aktualnej pozycji w strumieniu.
# - flush() dotyczy przekazywania danych z bufora do kolejnej warstwy I/O.
# Dlatego opróżnienie bufora nie oznacza resetowania kursora.

## EXERCISE 142 — buffering=0
# no sample file this time

with open('sample.bin', 'wb', buffering=0) as file:
    print(file.write(b'Python'))
    print(file.tell())

    print(file.write(b'Ruby'))
    print(file.tell())

    print(file.closed)

print(file.closed)

# 1. Co zwrócą oba wywołania write()?
# 6
# 4

# 2. Jakie będą wartości tell()?
# 6
# 10

# 3. Jakie będą wartości closed?
# False
# True

# 4. Dlaczego write() w trybie binarnym przyjmuje bytes, a nie str?
# Ponieważ te typy reprezentują różne rzeczy:
# - str reprezentuje tekst, czyli ciąg znaków Unicode.
# - bytes reprezentuje sekwencję bajtów, czyli wartości z zakresu 0–255.
# To różne reprezentacje danych.

## EXERCISE 143 — Encoding and Decoding
text = 'ą€'
encoded = text.encode('utf-8')
decoded = encoded.decode('utf-8')

print(len(text))
print(len(encoded))
print(len(decoded))

print(encoded == text)
print(decoded == text)

# 1. Jakie wartości zwrócą trzy wywołania len()?
# 2
# 5
# 2

# 2. Co zwróci encoded == text? Dlaczego?
# False. Poniewaz te zmienne maja inne typy. encodeed to klasa bytes. text to klasa str. 

# 3. Co zwróci decoded == text? Dlaczego?
# True. Poniewaz. decoded to przywrocony pierwrotny text

# 4. Czy encode() i decode() modyfikują oryginalny obiekt, czy tworzą nowy?
# str i bytes są typami immutable.
# encode() i decode() nie modyfikują obiektów wejściowych — zwracają obiekty wynikowe.

## EXERCISE 144 — Encoding errors
text = 'Python ą'

print(text.encode('ascii', errors='ignore'))
print(text.encode('ascii', errors='replace'))

try:
    print(text.encode('ascii'))
except UnicodeEncodeError as error:
    print(type(error).__name__)

# b'Python'
# b'Python ?'
# UnicodeEncodeError

print(text.encode('ascii', errors='ignore')) # b'Python'
# Pomijamy 'ą'. Niemozemy tego znaku zakodować, poniewaz znajduje się on poza zakresem ASCII. Więc ignorujemy error, jednoczesnie pomijając ten znak w trakcie konwersji.
print(text.encode('ascii', errors='replace')) # b'Python ?'
# Zastępujemy 'ą' znakiem: '?'. Niemozemy tego znaku zakodować, poniewaz znajduje się on poza zakresem ASCII. Więc zamieniamy ten znak na znak zastępczy w trakcie konwersji.
# w kodowaniu ASCII jest to bajt 0x3F

# blok: try/except:
# 1. encode('ascii') próbuje zakodować tekst.
# 2. Nie może zakodować ą.
# 3. Zostaje zgłoszony UnicodeEncodeError.
# 4. except przechwytuje wyjątek.
# 5. type(error).__name__ zwraca nazwę jego klasy jako str.

# type(error) -> <class 'UnicodeEncodeError'>
# type(error).__name__ -> 'UnicodeEncodeError'

## EXERCISE 145 — Decoding errors
data = b'Python \xff'

print(data.decode('utf-8', errors='ignore'))
print(data.decode('utf-8', errors='replace'))

try:
    print(data.decode('utf-8'))
except UnicodeDecodeError as error:
    print(type(error).__name__)

# predicted output:
# Python
# Python �
# UnicodeDecodeError

# Różnica między encoding i decoding:
# | Operacja                  | errors='replace' | Zastępczy znak
# | Encoding (str → bytes)	  | Bajt zastępczy	 | ? (0x3F w ASCII)
# | Decoding (bytes → str)	  | Znak zastępczy   | � (U+FFFD)

# Różnica:
# - podczas encoding wynik musi być reprezentowalny w docelowym kodowaniu, tutaj ASCII.
# - podczas decoding Python tworzy obiekt str, więc może użyć Unicode Replacement Character.

## EXERCISE 146 — Reading a file with the wrong encoding
# Mamy plik zapisany jako UTF-8:
with open('sample.txt', 'w', encoding='utf-8') as file:
    file.write('Python ą')

# Następnie odczytujemy go z użyciem ASCII:
with open('sample.txt', 'r', encoding='ascii') as file:
    content = file.read()

print(content)
# output: UnicodeDecodeError: 'ascii' codec can't decode byte 0xc4 in position 7: ordinal not in range(128)

# 1. Czy read() zwróci tekst?
# Nie. read() rozpocznie odczyt, ale nie zakończy go poprawnie.
# Podczas dekodowania napotka bajty reprezentujące 'ą', których ASCII nie potrafi zdekodować.

# 2. Czy wystąpi wyjątek? Jeśli tak, jaki?
# UnicodeDecodeError — problem z konwersją bytes → str.
# Tutaj czytamy plik, więc wykonujemy decoding.

# 3. Czy plik zostanie zamknięty mimo wyjątku?
# Tak. Wyjątek propaguje się poza blok with, ale zanim to nastąpi, Python wywołuje __exit__() context managera. W przypadku pliku powoduje to jego zamknięcie.

## EXERCISE 147 — pathlib.Path: working with file paths
from pathlib import Path

path = Path('data/sample.txt')

# predicted for:
print(path.name) # sample.txt
print(path.stem) # sample
print(path.suffix) # .txt
print(path.parent) # data
print(path.is_absolute()) # False

## EXERCISE 148 — Checking filesystem entries

# Załóżmy następującą strukturę:
# project/
# ├── data/
# │   └── sample.txt
# └── README.md

# Uruchamiamy kod z katalogu project/. Wiec zakladamy ze plik istnieje.
from pathlib import Path

path = Path('data/sample.txt')

# Predicted output for:
print(path.exists()) # True
print(path.is_file()) # True
print(path.is_dir()) # False

# 1. Co zwróci path.exists(), jeśli ścieżka wskazuje na istniejący katalog zamiast pliku?
# True

# 2. Czy path.is_file() sprawdza rozszerzenie .txt, czy rzeczywisty typ wpisu w filesystemie?
# sprawdza rzeczywisty typ wpisu w filesystemie

## EXERCISE 149 — Joining paths with /

# pathlib pozwala łączyć ścieżki za pomocą operatora /.

# Nie jest to dzielenie. Path implementuje operator overload (__truediv__), dzięki czemu składnia jest naturalna dla budowania ścieżek.

from pathlib import Path

base = Path('/home/user/project')
data = base / 'data'
file = data / 'sample.txt'

# Przewidź output — bez uruchamiania kodu.
print(data) # home/user/project/data
print(file) # home/user/project/data/sample.txt
print(file.parent) # home/user/project/data
print(file.name) # sample.txt
print(file.is_absolute()) # True

# 1. Czy base / 'data' modyfikuje istniejący obiekt base?
# Nie

# 2. Jaki będzie wynik, jeśli zamiast 'data' użyjemy: base / '/data' (czyli ścieżki absolutnej)?
# wynik: /data

# Absolutny prawy operand zastępuje wcześniejszą ścieżkę. Nie jest do niej doklejany.
# To ważna właściwość operatora / w pathlib.

# example:
base = Path('/home/user/project')

print(base / 'data')
print(base / '/data')
print(base / '/tmp/file.txt')

# Absolutność: w POSIX ścieżka zaczynająca się od / jest absolutna. Nie musi zawierać nazwy katalogu ani pliku.

# 3. Czy łączenie ścieżek w ten sposób sprawdza istnienie katalogów lub plików?
# Nie. Pozwala łączyć ściezki. Wciąz nie odczytuje go i nie sprawdza, czy istnieje.

## EXERCISE 150 — Creating directories with mkdir()

# Path.mkdir() tworzy katalog w filesystemie.

# parametry:
# - parents=False — domyślnie nie tworzy brakujących katalogów nadrzędnych.
# - exist_ok=False — domyślnie zgłasza FileExistsError, jeśli katalog już istnieje.

# Przykład:
from pathlib import Path

path = Path('project/data/reports')

path.mkdir(parents=True, exist_ok=True)

print(path.exists())
print(path.is_dir())

# Załóżmy, że początkowo istnieje tylko katalog project/, a data/ i reports/ jeszcze nie istnieją.

# Przewidź output — bez uruchamiania kodu.
# True
# True

# 1. Co się stanie, jeśli usuniemy parents=True?
# mkdir(parents=True, exist_ok=True) tworzy brakującą strukturę katalogów:
# project/
# └── data/
#     └── reports/

# └── parents=False -> FileNotFoundError -> Python próbuje utworzyć tylko ostatni katalog, bez tworzenia brakujących katalogów nadrzędnych.

# 2. Co się stanie, jeśli usuniemy exist_ok=True i katalog reports/ już istnieje?
# └── exist_ok=False -> FileExistsError

# exist_ok=True toleruje istniejący katalog. Nie oznacza, że operacja ignoruje wszystkie błędy filesystemu.

# 3. Czy mkdir() tworzy również plik, jeśli ścieżka kończy się nazwą z rozszerzeniem .txt?
# Nie. Utworzy katalog o nazwie report.txt, a nie plik tekstowy.
# Rozszerzenie jest tylko częścią nazwy. Filesystem nie interpretuje .txt jako instrukcji utworzenia pliku.

## EXERCISE 151 — Removing files and directories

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

## EXERCISE 152 — rename() vs replace()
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

## EXERCISE 153 — glob() and rglob()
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

## EXERCISE 154 - Filtering files by extension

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

## EXERCISE 155 — Path.is_file() vs Path.is_dir()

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

## EXERCISE 156 — Path.iterdir() vs Path.glob()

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

## EXERCISE 157 — Path.resolve() and absolute paths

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

## EXERCISE 158 — Path.samefile()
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

## EXERCISE 159 — Path.stat() and file metadata

# system POSIX (macOS/Linux); plik data/users.csv istnieje; zawartość pliku to dokładnie: 'Python'; plik nie zawiera końcowego znaku nowej linii.

from pathlib import Path

path = Path('data/users.csv')

metadata = path.stat()

# 1. Jakie wartości zostaną wypisane?
print(metadata.st_size)                                           # 6
print(len(path.read_text(encoding='utf-8')))                      # 6
print(metadata.st_size == len(path.read_text(encoding='utf-8')))  # True
print(path.is_file())                                             # True

# 2. Dlaczego st_size i len(read_text()) mogą zwracać różne wartości?
# A. Bajty ≠ znaki
# |-> W UTF-8: ą zajmuje 2 bajty oraz € zajmuje 3 bajty.
# B. Kodowanie
# |-> Rozmiar pliku na filesystemie jest wyrażony w bajtach. read_text() dekoduje bajty do obiektu str.
# Nie ma więc gwarancji, że liczba bajtów będzie równa liczbie znaków.

# 3. Czy st_size mierzy liczbę znaków, czy liczbę bajtów?
# bajtów

# 4. Czy stat() i read_text() wykonują tę samą kategorię operacji?
# - stat()      | Filesystem metadata operation | Pobiera metadane wpisu
# - read_text() |	File content I/O              | Odczytuje i dekoduje zawartość pliku

## EXERCISE 160 - Path.read_text() and Path.write_text()

# data/ istnieje ; users.txt początkowo zawiera Ruby ; Używamy UTF-8.

from pathlib import Path

path = Path('data/users.txt')

result = path.write_text('Python\ną', encoding='utf-8')

# 1. Jakie wartości zostaną wypisane?
print(result)                               # 8
print(path.stat().st_size)                  # 9

content = path.read_text(encoding='utf-8')

print(repr(content))                        # Python\ną
print(len(content))                         # 8
print(len(content.encode('utf-8')))         # 9

# 2. Dlaczego result nie będzie równy path.stat().st_size?
# - write_text() zwraca liczbę zapisanych znaków.
# - stat().st_size zwraca rozmiar pliku w bajtach.

# 3. Czy write_text() dopisuje tekst do istniejącej zawartości, czy ją zastępuje?
# write_text() zastępuje istniejącą zawartość pliku. Nie jest to odpowiednik trybu a (append).

# 4. Czy read_text() zwraca str, czy bytes?
# str

## EXERCISE 161 — Path.read_bytes() and Path.write_bytes()

from pathlib import Path

path = Path('data/sample.bin')

result = path.write_bytes('ą€'.encode('utf-8'))

data = path.read_bytes()

# 1. Jakie wartości zostaną wypisane?
print(result)                              # 5
print(data)                                # b'\xc4\x85\xe2\x82\xac'
print(len(data))                           # 5
print(len(data.decode('utf-8')))           # 2
print(type(data).__name__)                 # atrybut __name__ z obiektu reprezentującego typ: bytes
print(type(data.decode('utf-8')).__name__) # atrybut __name__ z obiektu reprezentującego typ: str

# 2. Dlaczego result jest równy len(data)?
# - write_bytes() zwraca liczbę zapisanych bajtów.
# - read_bytes() zwraca bytes.
# - len(bytes) zwraca liczbę bajtów.

# 3. Czy write_bytes() zastępuje istniejącą zawartość pliku?
# tak

# 4. Czy read_bytes() wykonuje jakiekolwiek automatyczne dekodowanie?
# nie

# 5. Jaka jest zasadnicza różnica między read_bytes() a read_text() na poziomie operacji I/O?
# - read_bytes() zwraca bajty bez dekodowania.
# - read_text() odczytuje bajty i dekoduje je zgodnie z podanym encodingiem.

## EXERCISE 162 — Path.open() vs open()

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

## EXERCISE 163 — Path.touch()
# - katalog data/ istnieje;
# - sample.txt początkowo nie istnieje;
# - existing.txt istnieje i zawiera Python.

from pathlib import Path

new_file = Path('data/sample.txt')
existing_file = Path('data/existing.txt')

result = new_file.touch()

# 1. Jakie wartości zostaną wypisane?
print(result)
# None
print(new_file.exists())
# True
print(new_file.is_file())
# True
print(new_file.stat().st_size)
# 0

existing_file.touch()

print(existing_file.read_text(encoding='utf-8'))
# Python

try:
    new_file.touch(exist_ok=False)
except FileExistsError:
    print('File already exists')
# File already exists

# 2. Co zwraca touch() po pomyślnym wykonaniu?
# None

# 3. Czy touch() zmienia zawartość istniejącego pliku?
# Nie zmienia jej. touch() nie otwiera pliku w trybie zapisu i nie wykonuje truncation.

# 4. Jaka jest różnica między exist_ok=True i exist_ok=False?
# True	-> Aktualizuje znaczniki czasu, bez wyjątku
# False	-> FileExistsError (jesli plik istnieje)

# 5. Czy touch() utworzy również brakujący katalog nadrzędny data/?
# touch() nie tworzy brakujących katalogów.

## EXERCISE 164 - Path.open() with append mode

# - data/log.txt istnieje.
# - Początkowa zawartość: START\n.
# - Kod wykonuje się w katalogu project.

from pathlib import Path

path = Path('data/log.txt')

with path.open('a', encoding='utf-8') as file:
# 1. Jakie wartości zostaną wypisane?
    print(file.tell())      # 6
    file.write('Python\n')
    print(file.tell())      # 13
    file.seek(0)
    file.write('Ruby\n')
    print(file.tell())      # 18

print(repr(path.read_text(encoding='utf-8'))) # START\nPython\nRuby\n

# 2. Dlaczego seek(0) nie powoduje nadpisania początku pliku w trybie a?
# Append mode wymusza zapis na końcu pliku niezależnie od aktualnej pozycji ustawionej przez seek().
# - seek() zmienia pozycję strumienia;
# - append mode określa miejsce wykonywania zapisów.

# 3. Czy tell() zwraca pozycję kursora, czy rozmiar pliku?
# Zwraca aktualną pozycję strumienia (kursora), a nie rozmiar pliku jako osobną właściwość.

# 4. Czy Path.open('a') zachowuje się inaczej niż open(path, 'a')?
# Wybór API nie zmienia semantyki append mode.

## EXERCISE 165 — Path.with_suffix() and Path.with_name()

from pathlib import Path

path = Path('data/archive/users.csv')

suffix_path = path.with_suffix('.json')
name_path = path.with_name('orders.csv')
stem_path = path.with_stem('customers')

# 1. Jakie wartości zostaną wypisane?
print(path)                               # PosixPath('data/archive/users.csv')
print(suffix_path)                        # PosixPath('data/archive/users.json')
print(name_path)                          # PosixPath('data/archive/orders.csv')
print(stem_path)                          # PosixPath('data/archive/customers.csv')

print(path.exists())                      # False
print(path == suffix_path)                # False
print(path.parent == suffix_path.parent)  # True

# 2. Czy with_suffix() i with_name() modyfikują oryginalny obiekt?
# nie. 'tylko' zwracaja nowy

# 3. Czy with_suffix('.json') zmienia również katalog nadrzędny?
# nie.

# 4. Jaka jest różnica między with_name() a with_stem()?
# with name moze zmienic rozszerzenie

# 5. Czy te metody wymagają, aby wskazywany plik istniał?
# nie

# IMPORTANT ! 
# with_suffix() nie jest metodą do dowolnego przetwarzania rozszerzeń złożonych.
# archive.tar.gz
# -> suffix: .gz,
# -> stem: archive.tar.

## EXERCISE 166 — Path.is_relative_to() and Path.relative_to()

from pathlib import Path

base = Path('/home/user/project')
path = Path('/home/user/project/data/users.csv')
other = Path('/home/user/archive/users.csv')

# 1. Jakie wartości zostaną wypisane?
print(path.is_relative_to(base))  # True
print(other.is_relative_to(base)) # False

print(path.relative_to(base))     # data/users.csv

try:
    print(other.relative_to(base))
except ValueError:
    print('Path is outside base') # Path is outside base

# 2. Czy is_relative_to() wykonuje rekurencyjne sprawdzanie filesystemu?
# is_relative_to() nie wykonuje operacji filesystemowych.

# 3. Czy relative_to() modyfikuje oryginalną ścieżkę?
# relative_to() zwraca nowy obiekt Path. Oryginalny pozostaje bez zmian.

# 4. Czy is_relative_to() i relative_to() automatycznie rozwiązują .. oraz symlinki? ORAZ 5. Dlaczego relative_to() zgłasza ValueError, zamiast zwracać ścieżkę z ../?

# Obie metody operują na składni ścieżek. Nie wykonują automatycznie resolve().
# Nawet jeśli po rozwiązaniu .. ścieżka prowadzi gdzie indziej, metoda nie wykonuje takiej analizy.

# relative_to() nie jest metodą obliczającą dowolną relatywną ścieżkę między dwoma punktami.
# Jeśli warunek nie jest spełniony, zgłasza ValueError.

## EXERCISE 167 — Path.relative_to() vs Path.parents

from pathlib import Path

path = Path('/home/user/project/data/archive/users.csv')

# 1. Jakie wartości zostaną wypisane?
print(path.parent)      # /home/user/project/data/archive
print(path.parents[0])  # /home/user/project/data/archive
print(path.parents[2])  # /home/user/project
print(path.parents[-1]) # /

print(path.parent == path.parents[0])                # True
print(path.parents[2] == Path('/home/user/project')) # True
print(len(path.parents))                             # 6

# 2. Dlaczego parents[0] odpowiada parent?
# .parent zwraca bezpośredniego rodzica, a .parents[0] jest pierwszym elementem sekwencji wszystkich rodziców.

# 3. Czy parents sprawdza istnienie katalogów w filesystemie?
# Nie. To operacja na reprezentacji ścieżki.

# 4. Co się stanie, jeśli spróbujemy odczytać path.parents[10]?
# Indeks poza zakresem - Zgłosi IndexError.

# 5. Czy parents można iterować i wykorzystać np. do znalezienia konkretnego katalogu nadrzędnego?
# parents jest sekwencją, a nie iteratorem ani generatorem. WIEC: next(path.parents) -> error
# for parent in path.parents:    print(parent) -> works, ponieważ sekwencja jest iterowalna.

## EXERCISE 168 — Filesystem Integration

# Filesystem:
# project/
# └── data/
#     ├── users.csv
#     ├── orders.csv
#     ├── notes.txt
#     └── archive/
#         └── old_users.csv

# Expected filesystem after execution
# Dla:
# process_csv_files(Path('data'), Path('output/csv'))

# oczekiwany rezultat:
# project/
# ├── data/
# │   ├── users.csv
# │   ├── orders.csv
# │   ├── notes.txt
# │   └── archive/
# │       └── old_users.csv
# └── output/
#     └── csv/
#         ├── users.csv
#         ├── orders.csv
#         └── old_users.csv

# Expected return value: 3

from pathlib import Path

def process_csv_files(source: Path, destination: Path) -> int:
    if not source.exists():
        raise FileNotFoundError(source)

    if not source.is_dir():
        raise NotADirectoryError(source)

    new_catalog_path = (source.parent / destination)
    new_catalog_path.mkdir(parents=True, exist_ok=True)
    counter = 0

    for file_path in source.rglob('*.csv'):
        if file_path.is_file():
            with file_path.open('r', encoding='utf-8') as file:
                content = file.read()

            new_file_path = (new_catalog_path / file_path.name)

            with new_file_path.open('w', encoding='utf-8') as new_file:
                new_file.write(content)

            counter += 1

    return counter

source = Path('/Users/radoslawmilner/Desktop/python_fundamentals/project/data')
destination = Path('output/csv')
process_csv_files(source, destination)
# 3

## EXERCISE 169 — File Processing: Practical Integration

from pathlib import Path

def process_transactions(source: Path, destination: Path) -> int:
    if not source.exists():
        raise FileNotFoundError(source)

    if not source.is_file():
        raise IsADirectoryError(source)
    
    counter = 0
    valid_currencies = { 'EUR', 'USD', 'PLN', 'GBP' }

    with source.open('r', encoding='utf-8') as source_file:
        header = next(source_file, None)
        if header is None:
            return 0

        with destination.open('w', encoding='utf-8') as destination_file:
            for line in source_file:
                stripped_line = line.rstrip('\r\n')

                try:
                    front_id, amount, currency = stripped_line.split(',')
                except ValueError:
                    continue # wiersz bez dokładnie 3 pól -> pomiń

                try:
                    int_id = int(front_id)
                    float_amount = float(amount)
                except ValueError:
                    continue # nieprawidłowe ID lub kwota -> pomiń

                if currency not in valid_currencies:
                    continue # nieprawidłowa waluta -> pomiń

                str_front_id = str(int_id)
                str_amount = str(float_amount)

                valid_line = ','.join([str_front_id, str_amount, currency]) + '\n'
                destination_file.write(valid_line)
                counter += 1

    return counter

source = Path('transactions.txt')
destination = Path('valid_transactions.csv')
process_transactions(source, destination)
# 5

# Przetwarzanie strumieniowe
# Teraz masz rzeczywisty pipeline:
# Read line
#    ↓
# Strip newline
#    ↓
# Split fields
#    ↓
# Validate structure
#    ↓
# Convert types
#    ↓
# Validate currency
#    ↓
# Serialize
#    ↓
# Write


## EXERCISE 170 — File Handling: Final Review
## EXERCISE 170.1 — File lifecycle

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

## EXERCISE 170.2 - Cursor management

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

## EXERCISE 170.3 - Write modes

with open('data.txt', 'r+', encoding='utf-8') as file:
    file.write('Go')

with open('data.txt', 'w', encoding='utf-8') as file:
    file.write('Go')

# 1. Jaka będzie końcowa zawartość pliku w obu przypadkach?
# dla: r+ : Gothon\nRuby
# dla: w  : Go

# 2. Dlaczego r+ i w dają różne rezultaty?
# poniewaz r+ nie obcina pliku przy otwarciu

## EXERCISE 170.4 - pathlib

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

## EXERCISE 170.5 — Design review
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