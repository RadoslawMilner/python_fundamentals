# Module 08.3 — File Handling

# Exercise 121 — File lifecycle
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

# Exercise 122 — File modes
open("sample.txt", "r")
# operacja sie powiedzie poniewaz plik juz istnieje.

open("sample.txt", "w")
# operacja sie powiedzie. plik zostanie nadpisany poniewaz juz istnieje.

open("sample.txt", "a")
# operacja sie powiedzie. zostanie dopisane ządanie do pliku, poniewaz juz istnieje.

open("sample.txt", "x")
# operacja sie nie powiedzie. powinien pojawic sie wyjatek, jesli bedzie to w bloku with

# IMPORTANT !!! FileExistsError nie wynika z użycia with. Wystąpi już podczas wywołania open().

# Exercise 123 — Read operations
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

# Exercise 124 — seek() and tell()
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

# Exercise 125 — Iterating over files
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line)

# Cały plik ładowany przed iteracją?	Nie
# Kursor przesuwa się podczas iteracji?	Tak
# Kursor po zakończeniu pętli?	EOF
# Druga pętla odczyta dane ponownie?	Nie
# Jak rozpocząć ponownie?	file.seek(0)

# Exercise 126 — read() vs readlines() vs iteration - konsekwencje wyboru metody.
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

# Exercise 127 — readline() i puste linie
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

# Exercise 128 — strip(), rstrip() i splitlines()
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

# Exercise 129 — strip(chars)
value = "www.example.com"

print(value.strip("w.com"))
print(value.lstrip("w"))
print(value.rstrip(".com"))

# predicted output:
# example
# .example.com
# www.example 

# Exercise 130 — write()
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

# Exercise 131 — writelines()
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

# Exercise 132 — write() vs writelines() + newline handling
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

# Exercise 133 — read(size) and cursor position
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

# Exercise 134 — readline() vs readlines()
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

# Exercise 135 — seek() with partial reads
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

# Exercise 136 — File iteration vs readlines()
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

# Exercise 137 — write() and file cursor positioning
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

# Exercise 138 — File modes: w, a, r+, a+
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

# Exercise 139 — r+ vs a+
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

# Exercise 140 — flush() and buffered writing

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

# Exercise 141 — open() and the buffering parameter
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

# Exercise 142 — buffering=0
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
# DRAFT
