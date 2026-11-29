## Module 08.3 — File Handling

Zaczynamy od mechanizmu obsługi plików w Pythonie. Najpierw poznamy cykl życia pliku, później operacje odczytu i zapisu.

1. open() — otwieranie pliku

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

Co tu się dzieje:
  1. `open()` otwiera plik i zwraca obiekt pliku.
  2. `write()` zapisuje tekst.
  3. `close()` zamyka plik i finalizuje zapis.

2. with open() — zarządzanie cyklem życia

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

3. `file.closed` zwraca `Boolean`. W bloku `with` -> `False`. Poniewaz blok `with` nie został jeszcze zakończony.
Po bloku `with` -> `True`

  `closed` jest atrybutem obiektu pliku, a nie metodą. Dlatego nie znajdziesz go jako `closed()`. [Atrybut closed](https://docs.python.org/3/library/io.html#io.IOBase.closed)

4. Po bloku `with` file nadal istnieje.

Python nie tworzy osobnego scope dla instrukcji with. Zmienna przypisana w bloku pozostaje dostępna po jego zakończeniu.
```python
with open("sample.txt", "w", encoding="utf-8") as file:
    passprint(file.closed)  # True
    print(type(file))   # <class '_io.TextIOWrapper'>
```

Masz nadal referencję do obiektu pliku, ale zasób jest zamknięty.

4. Czy można ponownie otworzyć plik?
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

`open()` przyjmuje ścieżkę do pliku, a nie zamknięty obiekt pliku.

Kluczowy model mentalny - Rozdzielamy trzy rzeczy:

| Element |	Stan po `with` |
| - | - |
| Zmienna `file` |	Istnieje |
| Obiekt pliku | Istnieje |
| Otwarty zasób systemowy |	Zamknięty |

To dokładnie ten sam model zarządzania zasobami, który poznaliśmy przy `ManagedConnection` i `ExitStack`.

5. Poznajmy teraz tryby otwierania plików.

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

6. Co można zrobić z zamkniętym obiektem?
Możesz nadal korzystać z jego właściwości i metod, które nie wymagają otwartego zasobu.

```python
print(type(file))
print(file.closed)       # True
print(file.name)         # sample.txt
print(file.mode)         # r
print(file.encoding)     # utf-8
print(repr(file))
```

7. Kodowanie i pozycja kursora

W trybie tekstowym ("r"):
- tell() zwraca wartość pozycji, którą można wykorzystać do późniejszego odtworzenia pozycji przez seek().
- Nie należy traktować tej wartości jako uniwersalnego indeksu znaku ani liczby bajtów.
- seek(7) jest poprawne jako absolutne ustawienie pozycji, ale przy bardziej złożonych kodowaniach nie oznacza po prostu siódmego znaku.

W trybie binarnym ("rb"):
- tell() zwraca pozycję w bajtach.
- seek(7) przesuwa kursor na ósmy bajt, licząc od początku (indeks 7).

Przykład różnicy:
```python
with open("sample.txt", "rb") as file:
    file.seek(7)
    print(file.tell())  # 7
```

Istotny model mentalny:

| Tryb | Pozycja kursora |
| - | - |
| Text (r) | Pozycja tekstowa, niekoniecznie indeks znaku |
| Binary (rb) |	Pozycja bajtowa |

8. Iterowanie obiektu pliku.

Cały plik NIE jest odczytywany przed iteracją
Obiekt pliku jest iteratorem.

Python wykorzystuje iterator protocol:
- `iter(file)` zwraca iterator pliku.
- `next(file)` pobiera kolejną linię.
- Kolejne wywołania `next()` pobierają następne linie.
- Po zakończeniu pliku iterator zgłasza StopIteration.

To jest mechanizm odczytu sekwencyjnego.

Nie jest potrzebna lista zawierająca wszystkie linie.

Po zakończeniu pętli wszystkie linie zostały odczytane. Kursor znajduje się na EOF.

Ważne rozróżnienie:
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

9. read() vs readlines() vs iteration

- A

```python
with open("large.txt", "r", encoding="utf-8") as file:
    data = file.read()
```

- B

```python
with open("large.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
```

- C

```python
with open("large.txt", "r", encoding="utf-8") as file:
    for line in file:
        process(line)
```

  1. Zapotrzebowanie na pamięć

  Zarówno A, jak i B mogą wymagać pamięci proporcjonalnej do rozmiaru całego pliku.

| Wariant | Operacja | Pamięć |
|-|-|-|
| A — `read()` | Cały plik jako jeden `str` |	O(n) |
| B — `readlines()` |	Cały plik jako lista `str` | O(n), dodatkowy narzut listy i obiektów |
| C — iteracja | Jedna linia naraz | Zwykle O(k), gdzie k to rozmiar przetwarzanej linii |

B może zużywać więcej pamięci niż A, ponieważ oprócz zawartości tekstowej utrzymuje listę i osobne obiekty reprezentujące linie.

Ważne: readlines() również nie odczytuje pliku stopniowo dla użytkownika. Odczytuje linie i gromadzi je w liście przed zwróceniem wyniku.

2. Przetwarzanie stopniowe

Pamiętać, ze (IMPORTANT !!!) obiekt pliku jest iteratorem, a nie generatorem. Oba mechanizmy realizują jednak lazy iteration.

```python
for line in file:
    process(line)
```

Python pobiera kolejną linię dopiero podczas kolejnej iteracji.

3. Czy C zawsze jest najlepszy?

Dobór zależy od charakteru operacji.

Przykłady:
- `read()` — potrzebujesz całej zawartości jako jednego ciągu znaków.
- `readlines()` — potrzebujesz listy linii, np. do wielokrotnego indeksowania.
- Iteracja — potrzebujesz przetwarzać dane sekwencyjnie, bez ładowania całości do pamięci.

Jeżeli `process(line)` przechowuje wszystkie linie w innej liście, to tracisz korzyść pamięciową iteracji.