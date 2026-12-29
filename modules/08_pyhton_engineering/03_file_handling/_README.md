# Module 08.3 — File Handling

Zaczynamy od mechanizmu obsługi plików w Pythonie. Najpierw poznamy cykl życia pliku, później operacje odczytu i zapisu.

## 1. open() — otwieranie pliku

Podstawowa funkcja:

```python
open(file, mode="r", encoding=None)
```

Zwraca obiekt pliku (file object), który udostępnia metody do odczytu, zapisu i zarządzania otwartym zasobem.

Przykład:

```python
file = open("sample.txt", "w", encoding="utf-8")

file.write("Hello Python")

file.close()
```

### Co tu się dzieje:
  1. `open()` otwiera plik i zwraca obiekt pliku.
  2. `write()` zapisuje tekst.
  3. `close()` zamyka plik i finalizuje zapis.

## 2. with open() — zarządzanie cyklem życia

Tutaj wykorzystujemy mechanizm, który właśnie ukończyliśmy:

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Hello Python")
```

Po opuszczeniu bloku with plik zostaje automatycznie zamknięty.

Mechanicznie:
- `open()` tworzy obiekt pliku.
- `__enter__()` udostępnia go jako `file`.
- Wykonuje się blok `with`.
- `__exit__()` zamyka plik.

Nawet gdy wewnątrz bloku wystąpi wyjątek, zamknięcie pliku nadal nastąpi.

## 3. `file.closed`

Zwraca `Boolean`. 

W bloku `with` zwraca: `False`. Poniewaz blok `with` nie został jeszcze zakończony.

Po bloku `with` zwraca: `True`. Poniewaz blok `with` został juz zakończony.

### `closed` jest atrybutem obiektu pliku, a nie metodą. Dlatego nie znajdziesz go jako `closed()`. [Atrybut closed](https://docs.python.org/3/library/io.html#io.IOBase.closed)

## 4. Po bloku `with` `file` nadal istnieje.

Python nie tworzy osobnego scope dla instrukcji `with`. Zmienna przypisana w bloku pozostaje dostępna po jego zakończeniu.

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    passprint(file.closed)  # True
    print(type(file))   # <class '_io.TextIOWrapper'>
```

Masz nadal referencję do obiektu pliku, ale zasób jest zamknięty.

## 5. Czy można ponownie otworzyć plik?

Tu ważne rozróżnienie:

```python
open("sample.txt", "r", encoding="utf-8")
```

Otwierasz plik ponownie, tworząc nowy obiekt pliku.

Natomiast:

```python
file.read()
```

Nie zadziała, ponieważ istniejący obiekt file jest już zamknięty. Dostaniesz `ValueError: I/O operation on closed file.`

#### `open()` przyjmuje ścieżkę do pliku, a nie zamknięty obiekt pliku.

### Kluczowy model mentalny - Rozdzielamy trzy rzeczy:

| Element |	Stan po `with` |
| - | - |
| Zmienna `file` |	Istnieje |
| Obiekt pliku | Istnieje |
| Otwarty zasób systemowy |	Zamknięty |

To dokładnie ten sam model zarządzania zasobami, który poznaliśmy przy `ManagedConnection` i `ExitStack`.

## 6. Poznajmy teraz tryby otwierania plików.

| Mode | Znaczenie |
| -----| ----------|
| `r`  | Odczyt. Plik musi istnieć. |
| `w`  | Zapis. Tworzy plik lub nadpisuje istniejący. |
| `a`  | Dopisywanie na końcu. Tworzy plik, jeśli nie istnieje. |
| `x`  | Tworzenie nowego pliku. Błąd, jeśli już istnieje. |
| `r+` | Odczyt i zapis. Plik musi istnieć. |
| `w+` | Odczyt i zapis. Tworzy lub nadpisuje. |
| `a+` | Odczyt i dopisywanie. Tworzy, jeśli nie istnieje. |
| `b`  | tryb binarny |
| `t`  | tryb tekstowy(domyślny) |

## 7. Co można zrobić z zamkniętym obiektem?

Możesz nadal korzystać z jego właściwości i metod, które nie wymagają otwartego zasobu.

```python
print(type(file))
print(file.closed)       # True
print(file.name)         # sample.txt
print(file.mode)         # r
print(file.encoding)     # utf-8
print(repr(file))
```

## 8. Kodowanie i pozycja kursora

### W trybie tekstowym `"r"`:
- `tell()` zwraca wartość pozycji, którą można wykorzystać do późniejszego odtworzenia pozycji przez `seek()`.
- Nie należy traktować tej wartości jako uniwersalnego indeksu znaku ani liczby bajtów.
- `seek(7)` jest poprawne jako absolutne ustawienie pozycji, ale przy bardziej złożonych kodowaniach nie oznacza po prostu siódmego znaku.

### W trybie binarnym `"rb"`:
- `tell()` zwraca pozycję w bajtach.
- `seek(7)` przesuwa kursor na ósmy bajt, licząc od początku (indeks 7).

Przykład różnicy:

```python
with open("sample.txt", "rb") as file:
    file.seek(7)
    print(file.tell())  # 7
```

### Istotny model mentalny:

| Tryb | Pozycja kursora |
| - | - |
| Text `'r'` | Pozycja tekstowa, niekoniecznie indeks znaku |
| Binary `'rb'` |	Pozycja bajtowa |

## 8. Iterowanie obiektu pliku.

**Cały plik NIE jest odczytywany przed iteracją**

Obiekt pliku jest iteratorem.

Python wykorzystuje iterator protocol:

- `iter(file)` zwraca iterator pliku.
- `next(file)` pobiera kolejną linię.
- Kolejne wywołania `next()` pobierają następne linie.
- Po zakończeniu pliku iterator zgłasza `StopIteration`.

To jest mechanizm odczytu sekwencyjnego.

Nie jest potrzebna lista zawierająca wszystkie linie.

Po zakończeniu pętli wszystkie linie zostały odczytane. Kursor znajduje się na EOF.

### Ważne rozróżnienie:
- Lazy iteration nie oznacza braku odczytu.
- Lazy iteration oznacza, że dane są pobierane stopniowo, zamiast ładować cały plik do pamięci.

Ponowny odczyt w jednym bloku `with` - nalezy uzyć: `seek()`, aby ustawić kursor na poządaną pozycję.

```python
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line)

    file.seek(0)

    print("--- SECOND ITERATION ---")

    for line in file:
        print(line)
```

**Ważna zasada: `seek(0)` ustawia strumień na początku. `next(file)` pobiera następną linię względem aktualnej pozycji, a nie względem poprzedniego stanu iteratora.**

## 9. Metody: read() vs readlines() vs iteration

### A:

```python
with open("large.txt", "r", encoding="utf-8") as file:
    data = file.read()
```

### B:

```python
with open("large.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
```

### C:

```python
with open("large.txt", "r", encoding="utf-8") as file:
    for line in file:
        process(line)
```

### 9.1. Zapotrzebowanie na pamięć

Zarówno A, jak i B mogą wymagać pamięci proporcjonalnej do rozmiaru całego pliku.

| Wariant | Metoda | Operacja | Pamięć |
|-|-|-|-|
| A | `read()` | Cały plik jako jeden `str` |	O(n) |
| B | `readlines()` |	Cały plik jako lista `str` | O(n), dodatkowy narzut listy i obiektów |
| C | iteracja | Jedna linia naraz | Zwykle O(k), gdzie k to rozmiar przetwarzanej linii |

B może zużywać więcej pamięci niż A, ponieważ oprócz zawartości tekstowej utrzymuje listę i osobne obiekty reprezentujące linie.

**Ważne: readlines() również nie odczytuje pliku stopniowo dla użytkownika. Odczytuje linie i gromadzi je w liście przed zwróceniem wyniku.**

### 9.2. Przetwarzanie stopniowe

### IMPORTANT !!! -> Obiekt pliku jest iteratorem, a nie generatorem. Oba mechanizmy realizują jednak lazy iteration.

  ```python
  for line in file:
      process(line)
  ```

Python pobiera kolejną linię dopiero podczas kolejnej iteracji.

### 9.3. Czy C zawsze jest najlepszy?

Dobór zależy od charakteru operacji.

Przykłady:
- `read()` — potrzebujesz całej zawartości jako jednego ciągu znaków.
- `readlines()` — potrzebujesz listy linii, np. do wielokrotnego indeksowania.
- Iteracja — potrzebujesz przetwarzać dane sekwencyjnie, bez ładowania całości do pamięci.

Jeżeli `process(line)` przechowuje wszystkie linie w innej liście, to tracisz korzyść pamięciową iteracji.

## 10. Pozycja/zachowanie strumienia - `write()` przesuwa kursor

Wynika to z semantyki operacji zapisu na strumieniu plikowym: zapis odbywa się w jego aktualnej pozycji, a po zapisaniu danych pozycja zostaje przesunięta za zapisany fragment.

To nie jest dodatkowa operacja wykonywana przez `write`(). To naturalna część zachowania strumienia.

Przykład:

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    print(file.tell())  # 0

    file.write("Python")
    print(file.tell())  # 6

    file.write(" Ruby")
    print(file.tell())  # 11
```

Pozycja zmienia się wraz z kolejnymi zapisami. Potwierdzenie wynika z połączenia dwóch elementów API:

`write()` zapisuje tekst do strumienia.

`tell()` zwraca aktualną pozycję strumienia.

Przesunięcie pozycji jest standardowym zachowaniem operacji zapisu w strumieniu.

Można to zweryfikować eksperymentalnie:

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    print(file.tell())       # 0
    file.write("Python")
    print(file.tell())       # 6
```

W trybie `w` plik zostaje najpierw wyczyszczony, ale to nie oznacza, że pozycja strumienia pozostaje na 0 po zapisie.

## 11. `write()` vs `writelines()`

| Metoda | Zwraca | Dodaje `\n` |
|-|-|-|
| `write()` | liczbę zapisanych znaków | Nie |
| `writelines()` | `None` | Nie |

## 12. Kursor Pointer przesuwanie shifting

### Przykład 1:

```python
with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read())) # 'Python\nRuby\nJava'
    len(repr(file.read())) # 2
```

Dlaczego wynik wynosi `2`?

### Kolejność wykonania:
  1. Pierwsze `file.read()` odczytuje całą zawartość pliku.
  2. Kursor znajduje się na końcu pliku (EOF).
  3. Drugie `file.read()` zwraca pusty string `''`.
  4. `repr('')` zwraca `"''"`.
  5. `len("''")` wynosi `2`.

To nie jest długość zawartości pliku. To długość reprezentacji pustego stringa.

### Przykład 2:

```python
with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read())) # 'Python\nRuby\nJava'
    len(file.read()) # 0
```

Dlaczego wynik wynosi `0`?

Drugi `read()` ponownie odczytuje pusty strumień.

```python
len('')  # 0
```

Dlaczego `len(file)` nie jest właściwym rozwiązaniem?

Obiekt pliku nie udostępnia długości zawartości przez `len()`.

```python
len(file)  # TypeError
```

Plik jest strumieniem danych, a nie kolekcją przechowującą wszystkie elementy z dostępnym rozmiarem.

**Ważne: `readline()`, `readlines()` i `read()` wszystkie konsumują dane ze strumienia i przesuwają jego pozycję. Różnią się przede wszystkim formatem zwracanych danych i zakresem odczytu.**

## 13. Prawidłowe obliczanie liczby znaków

### Metoda 1 — najprostsza:

```python
with open('sample.txt', 'r', encoding='utf-8') as file:
    len(file.read()) # 16
```

Zawartość zostaje odczytana raz, zapisana w zmiennej, a następnie mierzysz długość stringa.

### Metoda 2 — ponowny odczyt:

```python
with open('sample.txt', 'r', encoding='utf-8') as file:
    print(len(file.read()))
    file.seek(0)
    print(repr(file.read()))
```

`seek(0)` resetuje pozycję strumienia do początku.

### Metoda 3 — rozmiar pliku w bajtach:

```python
import os

print(os.path.getsize('sample.txt'))
```

**Uwaga: to zwraca liczbę bajtów, a nie znaków.**

### Ważne rozróżnienie

| Operacja | Co mierzy? |
|-|-|
| `len(content)` | Liczbę znaków w stringu |
| `len(content.encode('utf-8'))` | Liczbę bajtów w zakodowanym stringu |
| `os.path.getsize(path)` | Rozmiar pliku w bajtach |

Przykładowo:

```python
value = 'ą'

print(len(value))                    # 1
print(len(value.encode('utf-8')))    # 2
```

Wniosek: `read()` konsumuje strumień. 

Jeśli potrzebujesz wielokrotnie analizować odczytaną zawartość, zachowaj ją w zmiennej.

Jeśli pracujesz z dużymi plikami, rozważ przetwarzanie strumieniowe zamiast ładowania całości do pamięci.

## 14. Operacja wstawiania tekstu.

Ani `t`, ani inny tryb otwarcia pliku nie zapewnia operacji wstawiania tekstu.

Tryby `t` i `b` określają sposób obsługi danych:
- `t` — text mode (domyślny).
- `b` — binary mode.
Nie określają sposobu wstawiania lub nadpisywania zawartości.

Jeśli chcesz wstawić tekst w środku pliku, typowym rozwiązaniem jest:
- 1. Odczytać zawartość.
- 2. Zbudować nowy tekst z wstawionym fragmentem.
- 3. Zapisać całość ponownie.

Przykład:

```python
with open('sample.txt', 'r', encoding='utf-8') as file:
    content = file.read()

content = content[:2] + 'XYZ' + content[2:]

with open('sample.txt', 'w', encoding='utf-8') as file:
    file.write(content)
```

Dla oryginalnego Python otrzymasz: `PyXYZthon`

To podejście ładuje cały plik do pamięci. Przy dużych plikach trzeba rozważyć inne rozwiązanie.

## 15. Co odpowiada za nadpisywanie?

| Element |	Odpowiedzialność |
|-|-|
| Strumień | Utrzymuje aktualną pozycję odczytu/zapisu |
| Tryb `w` | Przy otwarciu obcina plik do zera |
| `write()` |	Zapisuje dane od aktualnej pozycji strumienia |

**Nadpisywanie istniejących danych wynika z semantyki zapisu do strumienia w aktualnej pozycji.**

Nie jest to szczególna właściwość trybu `w`.

Możesz to zaobserwować również w trybie `r+`, który pozwala czytać i zapisywać bez obcinania pliku przy otwarciu:

```python
with open('sample.txt', 'r+', encoding='utf-8') as file:
    file.seek(0)
    file.write('Ruby')
```

Jeżeli plik zawierał `Python`, wynik będzie `Rubyhon`.

## 16. Najważniejsze rozróżnienie: `a+`

| Operacja | Zachowanie |
|-|-|
| `seek(0)`	| Ustawia pozycję odczytu na początku |
| `read()`	| Odczytuje od aktualnej pozycji |
| `write()`	| Zapisuje na końcu pliku |
| `tell()`	| Zwraca aktualną pozycję strumienia |

Istotna uwaga: **tryb append gwarantuje dopisywanie na końcu, nawet jeśli pozycja strumienia została zmieniona. To nie jest zwykłe nadpisywanie w aktualnej pozycji, jak w `r+`.**

Zatem: `seek()` nie zmienia trybu otwarcia pliku. To dwa niezależne mechanizmy — pozycjonowanie strumienia i semantyka operacji zapisu.

## 17. Czym jest buforowanie (buffering)?

Wyobraź sobie zapis danych do pliku:

```python
with open('sample.txt', 'w', encoding='utf-8') as file:
    file.write('Python')
```

Można by oczekiwać, że każde wywołanie `write()` natychmiast przekaże dane do systemu operacyjnego, który zapisze je na dysku.

W praktyce Python stosuje dodatkową warstwę: buffer (bufor).

### Schemat wygląda następująco:

```text
Python application
(file.write('Python'))
      │
      │ Dane trafiają do bufora
      ▼
Python I/O buffer
(Tymczasowo przechowuje dane)
      │
      │ Przekazanie danych dalej
      ▼
Operating System
(Obsługa operacji zapisu)
      │
      │
      ▼
Storage device
(Fizyczny nośnik danych)
```

Bufor jest tymczasowym obszarem pamięci, w którym Python gromadzi dane przed przekazaniem ich do kolejnej warstwy.

Dlaczego Python stosuje buforowanie?

**Główny powód to wydajność.**

Operacje wejścia/wyjścia (I/O) mają określony koszt. Przekazywanie każdej małej porcji danych osobno oznaczałoby więcej operacji komunikacji z systemem operacyjnym.

Przykład:

```python
file.write('A')
file.write('B')
file.write('C')
```

Bez buforowania mogłyby wystąpić trzy osobne operacje przekazania danych do systemu operacyjnego.

Z buforowaniem Python może zgromadzić dane:

```
Buffer: ABC
```

i przekazać je dalej zbiorczo.

To ogranicza liczbę operacji systemowych i może znacząco poprawić wydajność, szczególnie przy dużej liczbie małych zapisów.

## 18. Czym jest `flush()`?

`flush()` wymusza opróżnienie bufora Pythona. -> `file.flush()`

Oznacza to, że dane oczekujące w buforze Pythona zostają przekazane do bazowego strumienia.

Ważne rozróżnienie:
- `flush()` nie zamyka pliku.
- `flush()` nie zmienia pozycji kursora.
- `flush()` nie gwarantuje fizycznego zapisania danych na nośniku.

Dlaczego ostatni punkt jest istotny?

Ponieważ system operacyjny również może buforować dane. Samo przekazanie danych z bufora Pythona do systemu operacyjnego nie oznacza jeszcze, że zostały fizycznie zapisane na dysku.

## 19. `flush()` vs `close()`?

Zamknięcie pliku obejmuje również opróżnienie bufora.

W uproszczeniu:

```
file.close()
    |
    v
flush pending data
    |
    v
close underlying stream
    |
    v
file.closed == True
```

Dlatego w typowym kodzie:

```python
with open('sample.txt', 'w', encoding='utf-8') as file:
    file.write('Python')
```

nie musisz ręcznie wywoływać `flush()`.

Po opuszczeniu bloku with kontekst manager zamyka plik. W trakcie zamykania oczekujące dane są opróżniane z bufora.

## 20. Kiedy ręczne `flush()` ma sens?

Przykładowo, gdy program zapisuje dane stopniowo, ale chce, żeby były przekazywane do systemu operacyjnego jeszcze przed zamknięciem pliku.

Może to być przydatne w przypadku:
- logów, które powinny być widoczne na bieżąco;
- długotrwałych procesów;
- komunikacji przez strumienie;
- programów, w których inny proces odczytuje aktualnie zapisywane dane.

Nie jest to jednak metoda gwarantująca trwałość danych na fizycznym nośniku. Do tego istnieje między innymi `os.fsync()`.

### SUM-UP:
- `write()` zapisuje dane do strumienia, który może korzystać z bufora.
- `flush()` wymusza przekazanie oczekujących danych dalej.
- `close()` zamyka strumień i wcześniej opróżnia bufor.

## 21. Funkcja `open()` i buffering

Funkcja `open()` udostępnia parametr buffering:

```python
open(file, mode='r', buffering=-1, encoding=None)
```

W trybie tekstowym i binarnym jego zachowanie jest nieco inne.

| Wartość | Tryb |Znaczenie |
|-|-|-|
| `-1` | Oba | Domyślne buforowanie systemowe |
| `0`	| Tylko tryb binarny | Wyłączenie buforowania
| `1`	| Tylko tryb tekstowy | Line buffering |
| większa od `1` | Oba | Bufor o określonym rozmiarze w bajtach |

Line buffering oznacza, że bufor jest opróżniany po napotkaniu znaku nowej linii podczas zapisu.

Przykład:

```python
with open('sample.txt', 'w', buffering=1, encoding='utf-8') as file:
    file.write('Python')
    file.write('\n')
    file.write('Ruby')
```

Pierwszy zapis nie zawiera nowej linii. Drugi ją zawiera, więc powoduje opróżnienie bufora.

**IMPORTANT: line buffering dotyczy przede wszystkim trybu tekstowego. Nie należy utożsamiać go z automatycznym opróżnianiem bufora po każdym `write()`.**

## 22. Tryb binarny

### 22.1. Dlaczego tryb binarny przyjmuje bytes, a nie str?

Ponieważ te typy reprezentują różne rzeczy.

`str` reprezentuje tekst, czyli ciąg znaków Unicode.

```python
value = 'Python'
```

`bytes` reprezentuje sekwencję bajtów, czyli wartości z zakresu 0–255.

```python
value = b'Python'
```

To nie są dwa sposoby zapisu tego samego typu danych. To różne reprezentacje danych.

### 22.2. Co się dzieje w trybie tekstowym?

Kiedy zapisujesz:

```python
file.write('Python')
```

Python musi zakodować tekst do bajtów, używając określonego kodowania. Przykładowo:

```python
'Python'.encode('utf-8')
# b'Python'
```

Mechanizm wygląda tak:

```text
str
(Tekst Unicode)
  │
  │ encode('utf-8')
  ▼
bytes
(Dane przekazywane do warstwy I/O)
```

Podczas odczytu zachodzi proces odwrotny: dekodowanie bajtów do tekstu.

### 22.3. Co się dzieje w trybie binarnym?

```python
with open('sample.bin', 'wb') as file:
    file.write(b'Python')
```

Przekazujesz już gotową sekwencję bajtów.

Dlaczego to ważne?

Nie każdy plik zawiera tekst. Przykładowo:
- obrazy PNG/JPEG;
- pliki PDF;
- archiwa ZIP;
- pliki wykonywalne;
- dane binarne z urządzeń.

Python nie powinien próbować interpretować takich danych jako tekstu Unicode.

### 22.4. Czy chodzi o pozycję bajtową?

W trybie binarnym:
- `tell()` zwraca pozycję w bajtach;
- `read(size)` odczytuje określoną liczbę bajtów;
- `write()` zwraca liczbę zapisanych bajtów.

Przykład:

```python
value = 'ą'

print(len(value))
print(len(value.encode('utf-8')))
# 1
# 2
```

Jeden znak Unicode zajmuje dwa bajty w UTF-8.

Właśnie dlatego w trybie tekstowym liczba znaków i liczba bajtów nie muszą być takie same.

### Najważniejsze rozróżnienie:

| | Text mode | Binary mode |
|-|-|-|
| Dane wejściowe `write()` | `str` |	`bytes` |
| Encoding/decoding |	Automatyczne | Brak |
| `read(size)` | Znaki |	Bajty |
| `tell()` | Opaque text position |	Pozycja bajtowa |
| `write()` zwraca | Liczbę znaków | Liczbę bajtów |

To ostatnie rozróżnienie łączy się z naszym wcześniejszym tematem `seek()` i `tell()`.

## 23. Encoding and Decoding

Zanim przejdziemy dalej z File Handling, uporządkujmy mechanizm konwersji `str` ↔ `bytes`.

### 23.1 Encoding

Encoding to konwersja tekstu `str` na sekwencję bajtów `bytes`.

```python
text = 'Python'

encoded = text.encode('utf-8')

print(type(encoded))
print(encoded)

# <class 'bytes'>
# b'Python'
```

Metoda `encode()` należy do typu `str`.

### 23.2. Decoding

Decoding to proces odwrotny: konwersja `bytes` na tekst `str`.

```python
data = b'Python'

decoded = data.decode('utf-8')

print(type(decoded))
print(decoded)
# <class 'str'>
# Python
```

Metoda decode() należy do typu bytes.

### 23.3. Dlaczego encoding ma znaczenie?

Ten sam znak może być reprezentowany przez różną liczbę bajtów, zależnie od kodowania.

1 Przykład UTF-8:

```python
text = 'Aą€'

encoded = text.encode('utf-8')

print(len(text))
print(len(encoded))
print(encoded)
# 3
# 6
# b'A\xc4\x85\xe2\x82\xac'
```

2 Przykład:

```python
'ą€'.encode('utf-8') # b'\xc4\x85\xe2\x82\xac'
```

To 5 bajtów:
- ą → 2 bajty: b'\xc4\x85'
- € → 3 bajty: b'\xe2\x82\xac'

### 23.4 Encoding errors

Teraz istotny problem praktyczny: co się dzieje, kiedy próbujemy zakodować znak, którego dane kodowanie nie obsługuje?

Przykład:

```python
text = 'ą'

encoded = text.encode('ascii')
```

ASCII obsługuje tylko znaki z zakresu 0–127. Znak ą znajduje się poza tym zakresem.

Python zgłosi: `UnicodeEncodeError`

Można kontrolować zachowanie przez parametr `errors`:

```python
text.encode('ascii', errors='strict')
text.encode('ascii', errors='ignore')
text.encode('ascii', errors='replace')
```

#### encoding:

| Tryb |	Zachowanie |
|-|-|
| `strict` |	Zgłasza wyjątek (domyślnie) |
| `ignore` |	Pomija znaki, których nie można zakodować |
| `replace` |	Zastępuje je znakiem zastępczym `?` |

#### decoding:

Nie każda sekwencja bajtów jest poprawnym tekstem UTF-8. Jeśli Python napotka nieprawidłową sekwencję:

- `strict` — domyślnie zgłasza `UnicodeDecodeError`.
- `ignore` — pomija nieprawidłowe bajty.
- `replace` — zastępuje je znakiem `�` (Unicode Replacement Character, U+FFFD).

### Jedna ważna konsekwencja:

`errors='ignore'` i `errors='replace'` mogą prowadzić do utraty danych.

Przykładowo:

```python
original = 'ą'
encoded = original.encode('ascii', errors='ignore')
decoded = encoded.decode('ascii')

print(original == decoded)
# False
```

Po pominięciu znaku nie ma już możliwości jego odtworzenia z otrzymanych bajtów.

W praktyce przy przechowywaniu danych tekstowych UTF-8 z `errors='strict'` jest zazwyczaj właściwym wyborem. Nie maskuje problemów z kodowaniem przez ciche usuwanie lub zastępowanie znaków.

## 24. `pathlib.Path`: working with file paths

Do tej pory pracowaliśmy z nazwami plików przekazywanymi bezpośrednio do `open()`.

Python udostępnia również `pathlib`, czyli bibliotekę do obiektowej obsługi ścieżek.

Najważniejszy element: `Path`.

```python
from pathlib import Path

path = Path('data/sample.txt')

print(path.name)
print(path.stem)
print(path.suffix)
print(path.parent)
print(path.is_absolute())
```

**Istotna uwaga architektoniczna - `pathlib` operuje na ścieżkach zgodnie z konwencjami systemu operacyjnego, na którym działa Python.**

Na macOS/Linux używa POSIX paths, na Windows — Windows paths.

### 24.1 Nowe pojęcia:

| Atrybut |	Znaczenie |
|-|-|
| `.name` |	Nazwa pliku wraz z rozszerzeniem |
| `.stem` |	Nazwa bez rozszerzenia |
| `.suffix` |	Rozszerzenie |
| `.parent` |	Katalog nadrzędny |
| `.is_absolute ()` |	Czy ścieżka jest absolutna |

### 24.2 Czy `Path()` sprawdza istnienie pliku?

Nie. **To ważne rozróżnienie.**

```python
path = Path('data/sample.txt')
```

Tworzy obiekt reprezentujący ścieżkę. Nie otwiera pliku, nie odczytuje go i nie sprawdza, czy istnieje.

Możesz utworzyć obiekt `Path` nawet dla:
- nieistniejącego pliku;
- nieistniejącego katalogu;
- ścieżki, do której nie masz uprawnień;
- ścieżki, która dopiero ma zostać utworzona.

Do sprawdzania istnienia służy:

```python
path.exists()
```

A bardziej szczegółowo:

```python
path.is_file()
path.is_dir()
```

Dokumentacja: [pathlib — Pure paths and concrete paths](https://docs.python.org/3/library/pathlib.html)

### 24.3 Ważne rozróżnienie: `PurePath` vs `Path`

pathlib ma dwie istotne kategorie:

| Klasa |	Odpowiedzialność |
|-|-|
| `PurePath` |	Operacje na strukturze ścieżki, bez dostępu do filesystemu |
| `Path` |	Operacje na ścieżce oraz dostęp do filesystemu |

`Path` dziedziczy możliwości `PurePath`,

Ale dodaje operacje takie jak:
- `exists()`,
- `is_file()`,
- `mkdir()`,
- `unlink()`,
- czy `read_text()`.

#### Wazne: `is_file()` sprawdza rzeczywisty typ wpisu w filesystemie, a nie rozszerzenie.

Przykładowo:
```python
Path('data/report.txt').is_file()
```

Może zwrócić `False`, jeżeli `report.txt` jest katalogiem.

Analogicznie plik bez rozszerzenia może zwrócić `True`.

### 24.4. A co z `Path.stat()`?

`stat()` pobiera metadane wpisu filesystemu, m.in.:
- `st_mode` — typ i uprawnienia;
- `st_size` — rozmiar;
- `st_mtime` — czas ostatniej modyfikacji;
- `st_ctime` — czas zmiany metadanych (znaczenie zależy od systemu).

Przykład:

```python
metadata = path.stat()print(metadata.st_size)print(metadata.st_mtime)
```

Można też sprawdzić typ wpisu przez `stat.S_ISREG()` i `stat.S_ISDIR()`.

Ale `stat()` nie jest po prostu zalecanym zamiennikiem `is_file()`. To API do bardziej szczegółowego odczytu metadanych.

#### Najważniejsze rozróżnienie:

| Operacja | Kontakt z filesystemem? |
|-|-|
| `Path('data/file.txt')`	| Nie |
| `path.name`	| Nie |
| `path.suffix`	| Nie |
| `path.parent`	| Nie |
| `path.exists()`	| Tak |
| `path.is_file()`	| Tak |
| `path.is_dir()`	| Tak |
| `path.stat()`	| Tak |

To jest granica między reprezentacją ścieżki a operacjami na rzeczywistym filesystemie.

Warto zapamiętać, że `Path` nie wykonuje automatycznie operacji I/O, ale udostępnia metody, które takie operacje wykonują.

## 25. `iterdir()` vs `glob()`

| Metoda	| Mechanizm |
|-|-|
| `iterdir()`	| Zwraca wszystkie bezpośrednie wpisy katalogu |
| `glob(pattern)` |	Zwraca wpisy bezpośrednio lub na określonym poziomie, które pasują do wzorca |
| `rglob(pattern)` |	Rekurencyjnie wyszukuje wpisy pasujące do wzorca |

Przykład:

Przykładowa struktura katalogu:

```text
project/
└── data/
    ├── users.csv
    ├── report.txt
    ├── archive/
    │   └── old_users.csv
    └── backup/
        └── backup.csv
```

```python
from pathlib import Path

data = Path('data')

data.iterdir()
data.glob('*.csv')
data.glob('*/*.csv')
data.rglob('*.csv')
```

### Ważne: poziomy dopasowania

data.glob('*.csv')

```text
Poziom 1 - bezpośrednio w data

├── users.csv
├── archive/
└── backup/
```

data.glob('*/*.csv')

```text
Poziom 2 - pliki w bezpośrednich podkatalogach

├── archive/
├── archive/old_users.csv
├── backup/old_users.csv
└── backup/backup.csv
```

## 26. `Path.resolve()` and absolute paths

`Path.resolve()` przekształca ścieżkę w ścieżkę absolutną, rozwiązuje komponenty `. `i `..` oraz rozwiązuje symlinki, jeśli występują.

```python
from pathlib import Path

path = Path('data/../data/users.csv')

print(path)
print(path.resolve())
```

Zakładając, że current working directory to `/home/user/project`, wynik będzie:

```
data/../data/users.csv
/home/user/project/data/users.csv
```

Istotne rozróżnienie:
- `Path(...)` tworzy obiekt reprezentujący ścieżkę.
- `.absolute()` tworzy ścieżkę absolutną, ale nie rozwiązuje symlinków ani nie normalizuje wszystkich komponentów.
- `.resolve()` rozwiązuje ścieżkę i zwraca jej absolutną postać.

| Operacja	| Co porównuje lub wykonuje |
| `Path(...)`	| Tworzy reprezentację ścieżki |
| `path == other` |	Porównuje ścieżki |
| `path.exists()`	| Sprawdza istnienie w filesystemie |
| `path.resolve()` |	Zwraca rozwiązaną ścieżkę absolutną |
| `path.samefile(other)` |	Sprawdza, czy ścieżki wskazują na ten sam plik filesystemu |

Ostatnia metoda jest kolejnym elementem API wartym poznania, ale nie będziemy jej jeszcze używać bez omówienia.

## 27. Transformacje reprezentacji ścieżki

Operują na obiekcie `Path` i zwracają nowy obiekt.

```python
path = Path('data/../data/users.csv')

resolved = path.resolve()
parent = path.parent
absolute = path.absolute()
```

Te operacje zwracają obiekty `Path`. Nie zmieniają oryginalnego obiektu ani nie wykonują operacji modyfikujących pliki.

### Operacje na filesystemie

| Metoda | Efekt | Zmiana obiektu `Path`? |
|-|-|-|
| `mkdir()` | 	Tworzy katalog |	Nie |
| `unlink()` | 	Usuwa plik lub symlink |	Nie |
| `rmdir()` | 	Usuwa pusty katalog |	Nie |
| `rename()` | 	Zmienia nazwę lub lokalizację |	Nie |
| `replace()` | 	Zmienia nazwę/lokalizację, zastępując cel |	Nie |

Przykład:

```python
path = Path('data/users.csv')
renamed = path.rename('data/customers.csv')

print(path)
# data/users.csv

print(renamed)
# data/customers.csv

print(path.exists())
# False

print(renamed.exists())
# True
```

Zwróć uwagę na dwie rzeczy:
- path nadal reprezentuje pierwotną ścieżkę, mimo że plik już pod nią nie istnieje.
- renamed reprezentuje nową ścieżkę, pod którą znajduje się plik.

### Właściwy model mentalny

`Path` jest obiektem reprezentującym ścieżkę. Nie jest samym plikiem ani katalogiem.

Dlatego:
- operacja na obiekcie `Path` może zwrócić nowy obiekt;
- operacja filesystemowa może zmienić rzeczywistość poza obiektem;
- obiekt `Path` nie aktualizuje automatycznie swojej wartości, gdy zmienia się filesystem.

To rozróżnienie jest ważniejsze niż ogólna reguła o niemutowalności `Path`.

Korekta: `Path` nie powinien być opisywany jako obiekt, którego wszystkie operacje są niemutowalne w sensie braku efektów ubocznych. Sam obiekt nie jest modyfikowany, ale metody mogą mieć istotne efekty uboczne w filesystemie.

### Najważniejszy wniosek architektoniczny

Warto zapamiętać trzy poziomy:

1. Path: lokalizacja - Gdzie coś może się znajdować?
```python
path = Path('data/users.csv')
```

2. Filesystem: rzeczywistość - Czy coś istnieje? Jaki jest stan zasobu?
```python
path.exists()path.is_file()
```

3. File object: otwarty zasób - Czy mogę czytać lub zapisywać dane?
```python
with path.open('r', encoding='utf-8') as file:
    content = file.read()
```

To rozdzielenie daje elastyczność, ale wymaga od programisty świadomego zarządzania stanem filesystemu i obsługi błędów.

W kontekście przyszłych projektów Data Engineering jest to szczególnie istotne: ścieżka do pliku, istnienie pliku, dostępność pliku i możliwość odczytania jego zawartości to cztery różne kwestie. Nie należy traktować ich jako jednego warunku.

## 28.`Path.samefile()`
Dotychczas porównywaliśmy obiekty `Path` przez `==`. Wiemy już, że porównanie ścieżek nie musi oznaczać, że wskazują one na ten sam plik.

`samefile()` sprawdza, czy dwie ścieżki wskazują na ten sam obiekt filesystemu.

Przykład:

```python
from pathlib import Path

path1 = Path('data/users.csv')
path2 = Path('data/../data/users.csv')

print(path1 == path2)
print(path1.samefile(path2))
```

### Ważne rozróżnienie

| Operacja | Wymaga istnienia ścieżki? | Co sprawdza? |
|-|-|-|
| path1 == path2 | Nie | Reprezentację ścieżek |
| path1.exists() | Nie | Istnienie |
| path1.samefile(path2) | Tak | Tożsamość obiektów filesystemu |

**Najważniejszy wniosek: `samefile()` nie jest bezpiecznym odpowiednikiem `==` dla dowolnych ścieżek. To operacja filesystemowa, która może zgłosić wyjątek.**

## 29 `Path.stat()` and file metadata

### 29.1 `Path.stat()`

`Path.stat()` zwraca obiekt `os.stat_result` zawierający metadane wpisu filesystemu.

Przykładowe właściwości:

| Atrybut |	Znaczenie |
|-|-|
| `st_size` |	Rozmiar w bajtach |
| `st_mtime` |	Czas ostatniej modyfikacji |
| `st_ctime` |	Czas zmiany metadanych lub utworzenia — zależnie od systemu |
| `st_mode` |	Informacje o typie i uprawnieniach |

Przykład:

```python
from pathlib import Path

path = Path('data/users.csv')
metadata = path.stat()

print(metadata.st_size)
print(metadata.st_mode)
```

`stat()` wykonuje rzeczywistą operację filesystemową. Jeśli ścieżka nie istnieje, może zgłosić `FileNotFoundError`.

### 29.2 file metadata

Metadata nie jest snapshotem zawartości

```python
metadata = path.stat()

path.write_text('Python Engineering', encoding='utf-8')
print(metadata.st_size)
print(path.stat().st_size)
# 6
# 18
```

Pierwszy `stat()` zwrócił metadane sprzed modyfikacji. Drugi pobiera je ponownie.

To ważne, ponieważ obiekt `os.stat_result` przechowuje wartości zwrócone podczas konkretnego wywołania `stat()`. Nie aktualizuje się automatycznie.


## 30. `Path.read_text()` and `Path.write_text()`

Dotychczas korzystaliśmy z:

```python
with open('data/users.txt', 'r', encoding='utf-8') as file:
    content = file.read()
```

`pathlib` udostępnia również metody bezpośrednio na obiekcie `Path`:

```python
path = Path('data/users.txt')
content = path.read_text(encoding='utf-8')
```

Analogicznie zapis:
```python
path.write_text('Python', encoding='utf-8')
```

Mechanizm

| Metoda	| Działanie |	Zwraca |
|-|-|-|
| `read_text()` |	Odczytuje cały plik i dekoduje tekst	| `str` |
| `write_text()` |	Koduje tekst i zapisuje do pliku	| Liczbę zapisanych znaków |
| `read_bytes()` |	Odczytuje cały plik jako bajty	| `bytes` |
| `write_bytes()` |	Zapisuje bajty	| Liczbę zapisanych bajtów |

Istotne:

- Metody samodzielnie otwierają i zamykają plik.
- `write_text()` domyślnie zastępuje dotychczasową zawartość pliku.
- `read_text()` odczytuje całą zawartość, nie udostępnia iteracji linia po linii.
- encoding dotyczy operacji tekstowych, nie binarnych.

## 31. `Path.read_bytes()` and `Path.write_bytes()`

Przechodzimy do binarnych operacji I/O przez `pathlib`.

Dotychczas:

```python
content = path.read_text(encoding='utf-8')
```

Teraz:

```python
data = path.read_bytes()
```

Różnica:
- `read_text()` odczytuje bajty i dekoduje je do `str`.
- `read_bytes()` zwraca surowe bajty jako `bytes`.
- `write_bytes()` zapisuje obiekt `bytes` bez kodowania tekstowego.

Przykład:

```python
path = Path('data/sample.bin')

result = path.write_bytes(b'Python')

print(result)             # 6
print(path.read_bytes())  # b'Python'
```

**Nie podajemy `encoding`, ponieważ operacje binarne nie wykonują kodowania ani dekodowania tekstu.**

## 32. `Path.touch()`

Tworzy plik, jeśli jeszcze nie istnieje. Jeśli plik już istnieje, domyślnie aktualizuje jego czas ostatniego dostępu i modyfikacji (zgodnie z zachowaniem systemu).

Sygnatura:

```python
Path.touch(mode=0o666, exist_ok=True)
```

Istotne parametry:
- `exist_ok=True` — nie zgłasza wyjątku, jeśli plik już istnieje.
- `exist_ok=False` — zgłasza `FileExistsError`, jeśli plik już istnieje.

`touch()` nie służy do zapisywania treści. To operacja na filesystemie.

## 33. Tworzenie brakujących katalogów nadrzędnych - `touch()` & `write_text()`

`touch()` nie tworzy brakujących katalogów.

I nie jest to przypadkowe ograniczenie. Metody pathlib mają dość jasno rozdzielone odpowiedzialności:
- `mkdir()` — tworzenie katalogów;
- `touch()` — tworzenie pliku;
- `write_text()` — zapis tekstu;
- `write_bytes()` — zapis bajtów.

Nie ma potrzeby, aby każda metoda samodzielnie tworzyła brakującą strukturę katalogów.

#### Rozwiązanie: `mkdir(parents=True, exist_ok=True)`

Nie musisz pisać wielu metod ani ręcznie tworzyć kolejnych poziomów katalogów.

```python
from pathlib import Path

path = Path('data/archive/2026/sample.txt')

path.parent.mkdir(parents=True, exist_ok=True)
path.touch()
```

Pierwsza instrukcja tworzy całą strukturę katalogów:

```
data/
└── archive/
    └── 2026/
```

Druga tworzy plik.

Ale można też użyć `write_text()`:

```python
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text('Python', encoding='utf-8')
```

W tym przypadku nie potrzebujesz `touch()`, ponieważ `write_text()` utworzy plik, jeśli go nie ma.

### Dlaczego nie ma jednej metody robiącej wszystko?

To kwestia separacji odpowiedzialności.

Wyobraź sobie, że `write_text()` automatycznie tworzyłoby wszystkie katalogi nadrzędne. Literówka w ścieżce mogłaby utworzyć nieoczekiwaną strukturę katalogów zamiast szybko ujawnić błąd.

Obecne API wymaga jawnej decyzji:

```python
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text('Python', encoding='utf-8')
```

Programista decyduje, czy brakująca struktura katalogów ma zostać utworzona.

Warto zapamiętać idiom:

```python
path.parent.mkdir(parents=True, exist_ok=True)
```

To bardzo częsty wzorzec w Pythonie, szczególnie przy zapisywaniu plików wynikowych w pipeline'ach danych.

### Można uzyskać dokładnie zachowanie VS Code

W Pythonie wystarczy mała funkcja:

```python
from pathlib import Path

def create_file(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch()

create_file(Path('data/archive/2026/sample.txt'))
```

Albo, jeśli chcemy od razu zapisać zawartość:

```python
def write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')
```

W ten sposób tworzymy własną operację wyższego poziomu, która łączy kilka operacji filesystemowych.

To właśnie robią często biblioteki i aplikacje: budują wygodniejsze abstrakcje na bazie bardziej elementarnych API.

## 34. `Path.with_suffix()` and `Path.with_name()`

Dotychczas poznaliśmy:
- `.name` — nazwa ostatniego komponentu;
- `.stem` — nazwa bez ostatniego suffixu;
- `.suffix` — ostatni suffix;
- `.parent` — katalog nadrzędny.

Teraz dwie metody pozwalające utworzyć zmodyfikowaną ścieżkę. Nie mutuja sciezki na ktorej te metody sa wywolywane.

### 34.1. `with_suffix()`

Zwraca nowy obiekt `Path` z zastąpionym suffixem.

```python
path = Path('data/users.csv')
new_path = path.with_suffix('.json')
print(new_path)
# data/users.json
```

### 34.2. `with_name()`

Zwraca nowy obiekt `Path` z zastąpioną nazwą ostatniego komponentu.

```python
path = Path('data/users.csv')
new_path = path.with_name('orders.csv')
print(new_path)
# data/orders.csv
```

Obie metody manipulują reprezentacją ścieżki. Nie zmieniają filesystemu.

## 35. `Path.is_relative_to()` and `Path.relative_to()` vs `Path.parents`

Mamy dwie metody o podobnych nazwach, ale różnych odpowiedzialnościach.

### 35.1. `is_relative_to()`

Sprawdza, czy jedna ścieżka znajduje się logicznie wewnątrz drugiej.

```python
from pathlib import Path

path = Path('/home/user/project/data/users.csv')
print(path.is_relative_to('/home/user/project'))
# True
```

Zwraca `True` lub `False`.

### 35.2. `relative_to()`

Zwraca ścieżkę względną względem wskazanej ścieżki bazowej.

```python
relative = path.relative_to('/home/user/project')
print(relative)
# data/users.csv
```

Jeśli ścieżka nie znajduje się wewnątrz wskazanej bazy, metoda zgłasza `ValueError`.

**Ważne: obie metody analizują składnię ścieżek. Nie sprawdzają, czy pliki lub katalogi rzeczywiście istnieją.**

| Metoda | Cel	| Filesystem |
| `is_relative_to()` | Sprawdzenie relacji składniowej	| Nie |
| `relative_to()` | Uzyskanie ścieżki względem przodka	| Nie |
| `resolve()`	| Rozwiązanie ścieżki absolutnej i symlinków	| Tak |
| `os.path.relpath()` | Obliczenie relatywnej ścieżki między lokalizacjami	| Nie |

### 35.3. `Path.parents`

Wcześniej poznaliśmy:

```python
path = Path('/home/user/project/data/archive/users.csv')

print(path.parent)
# /home/user/project/data/archive
```

`.parent` zwraca bezpośredni katalog nadrzędny.

Natomiast `.parents` udostępnia sekwencję wszystkich przodków ścieżki.

```python
print(list(path.parents))
```

Wynik:

```python
[
    PosixPath('/home/user/project/data/archive'),
    PosixPath('/home/user/project/data'),
    PosixPath('/home/user/project'),
    PosixPath('/home/user'),
    PosixPath('/home'),
    PosixPath('/')
]
```

Istotne:
- `.parent` — jeden poziom wyżej.
- `.parents` — wszystkie poziomy wyżej.
- `.parents` jest sekwencją, a nie metodą.
- Indeksowanie zaczyna się od najbliższego rodzica: `parents[0]`.

### 35.4. Iterowanie po `.parents`

`parents` jest sekwencją, a nie iteratorem ani generatorem.

Dlatego:

```python
next(path.parents)
```

nie zadziała. Ale:

```python
for parent in path.parents:    print(parent)
```

działa, ponieważ sekwencja jest iterowalna.

Możesz również uzyskać `iterator`:

```python
iterator = iter(path.parents)
print(next(iterator))
```

To dokładnie ta sama różnica między `iterable` a `iterator`, którą poznaliśmy w Module 07.