# Module 08.2 — Context Managers: Managing multiple resources

Przechodzimy do kolejnego zagadnienia: zarządzania wieloma zasobami.

Do tej pory zarządzaliśmy jednym zasobem:

```python
with Connection() as connection:
    connection.fetch_data()
```

W rzeczywistych systemach często potrzebujemy kilku zasobów jednocześnie.

### Przykładowo Financial Data Platform może korzystać z:

- połączenia z PostgreSQL;
- pliku z danymi wejściowymi;
- połączenia HTTP z API.

#### Każdy z tych zasobów ma własny lifecycle.

## 1. Problem — nested context managers

Rozważmy dwie klasy:

```python
class Database:
    def __enter__(self):
        print("Opening database")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing database")


class APIConnection:
    def __enter__(self):
        print("Connecting to API")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Disconnecting from API")
```

Możemy używać ich zagnieżdżając instrukcje / nested `with`:

```python
with Database() as db:
    with APIConnection() as api:
        print("Fetching exchange rates")

# Opening database
# Connecting to API
# Fetching exchange rates
# Disconnecting from API
# Closing database
```

**Ważna zasada: LIFO**

Zasoby są zwalniane w odwrotnej kolejności do kolejności ich pozyskiwania.

**LIFO = Last In, First Out.**

### Lifecycle
  1. Acquire Database -> Pierwszy otwarty zasób
  2. Acquire API -> Drugi otwarty zasób
  3. Release API -> Pierwszy zamknięty zasób
  4. Release Database -> Ostatni zamknięty zasób

Dlaczego?

Ponieważ drugi zasób może zależeć od pierwszego. Zamknięcie zasobów w odwrotnej kolejności pozwala zachować poprawny lifecycle.

## 2. `contextlib.ExitStack`

Python oferuje narzędzie, które upraszcza zarządzanie wieloma context managerami:

```python
from contextlib import ExitStack
```

Przykład:

```python
with ExitStack() as stack:
    db = stack.enter_context(Database())
    api = stack.enter_context(APIConnection())

    print("Fetching exchange rates")
```

#### Output będzie taki sam jak przy zagnieżdżonych `with`.

`ExitStack` pozwala dynamicznie dodawać context managery do jednego kontekstu.

### Jego główne zastosowania:
- liczba zasobów nie jest znana z góry;
- zasoby są dodawane warunkowo;
- zarządzamy wieloma zasobami w jednym miejscu;
- potrzebujemy kontrolować kolejność ich zwalniania.

Nie musimy jeszcze znać wszystkich metod `ExitStack`. Na razie skupiamy się na lifecycle.

## 3. Dlaczego LIFO?

To klasyczny mechanizm stosu:
- push — dodawanie zasobu;
- pop — zdejmowanie zasobu;
- LIFO — ostatni dodany jest pierwszym usuwanym.
Jest jeszcze jedna ważna konsekwencja.

Załóżmy zależność:

```
Database
  └── Transaction
        └── Cursor
```

Nie możemy bezpiecznie zamknąć Database, kiedy Transaction i Cursor nadal korzystają z tego zasobu.

LIFO naturalnie wspiera taki model zależności.

## 4. Exceptions i ExitStack

Callbacki mogą wykonywać operacje związane z obsługą wyjątków.

ExitStack nie jest jednak wyłącznie mechanizmem sprzątania.

Kolejne metody `__exit__()` mogą:
- otrzymywać informacje o wyjątku;
- tłumić wyjątki;
- propagować wyjątki;
- wpływać na informacje przekazywane kolejnym metodom `__exit__()`.

To zachowuje semantykę zagnieżdżonych instrukcji `with`.

## 5. Czy można używać ExitStack dla jednego zasobu?

Tak.

```python
with ExitStack() as stack:
    db = stack.enter_context(Database())
    db.fetch_data()
```

Technicznie jest to poprawne.

Jednak dla jednego znanego zasobu zwykle preferujemy:

```python
with Database() as db:
    db.fetch_data()
```

Dlaczego?

| Kryterium	| `with` | `ExitStack` |
| - | - | - |
| Jeden znany zasób |	Prostszy |	Więcej abstrakcji |
| Kilka znanych zasobów	| Bardzo dobry |	Dobry |
| Dynamiczna liczba zasobów |	Ograniczony |	Bardzo dobry |
| Warunkowe dodawanie zasobów	| Mniej wygodny |	Bardzo dobry |
| Czytelność	| Prosta struktura	| Elastyczne zarządzanie |

Nie chodzi przede wszystkim o wydajność. -> Chodzi o odpowiedni poziom abstrakcji.

**Zasada projektowa: nie używamy bardziej rozbudowanego narzędzia, jeżeli prostsza konstrukcja rozwiązuje problem równie dobrze.**

## 6. Dwa poziomy zarządzania

Mamy:
- `ExitStack.__exit__()` — zarządza całym stosem zasobów.
- `DataSource.__exit__()` — zarządza pojedynczym zasobem.

To nie są te same metody.

```python
with ExitStack() as stack:
    db = stack.enter_context(Database())
    api = stack.enter_context(APIConnection())
    bank = stack.enter_context(DataSource("bank_api"))
```

Załóżmy, że `bank.__enter__()` zgłasza wyjątek.

### Execution flow

| Akcja | Status | Efekt |
|-|-|-|
| `Database.enter()` | Success | `Database.__exit__()` zostaje zarejestrowane w ExitStack |
| `APIConnection.enter()` | Success | `APIConnection.__exit__()` zostaje zarejestrowane w ExitStack |
| `DataSource.enter()` | ConnectionError | `DataSource.__exit__()` nie zostaje zarejestrowane |
| `ExitStack.exit()` | Executed | Python opuszcza zewnętrzny blok with i wywołuje `ExitStack.__exit__()` |
| `APIConnection.exit()` | Zwalnia zasób |
| `Database.exit()` | Zwalnia zasób |

### Kluczowe rozróżnienie
 
| Metoda | Czy zostanie wykonana? |
| - | - |
| `ExitStack.__exit__()` |	Tak |
| `APIConnection.__exit__()` |	Tak |
| `Database.__exit__()`	| Tak |
| `DataSource.__exit__()`	| Nie |

Ponieważ `ExitStack.__exit__()` jest już częścią zewnętrznego bloku with. Jego wykonanie nie zależy od tego, czy wszystkie zasoby zostały poprawnie pozyskane.

Natomiast `DataSource.__exit__()` nie zostało zarejestrowane, ponieważ `DataSource.__enter__()` zakończyło się wyjątkiem.

**Zapamiętaj: `ExitStack` zarządza własnym lifecycle niezależnie od powodzenia inicjalizacji każdego kolejnego zasobu.**

To właśnie jest mechanizm zapewniający bezpieczeństwo wcześniej pozyskanych zasobów.

### Najważniejszy wniosek z Exercise 118:

ExitStack gwarantuje próbę wykonania wszystkich zarejestrowanych operacji cleanup. Błąd podczas jednej operacji cleanup nie blokuje pozostałych. To istotna właściwość przy zarządzaniu wieloma zasobami.

## 7. Czym jest Context Manager?

Context manager to obiekt, który zarządza wejściem i wyjściem z określonego kontekstu wykonania.

Jego głównym zadaniem jest zagwarantowanie wykonania określonych operacji:
- przed rozpoczęciem pracy w danym kontekście;
- po zakończeniu pracy w danym kontekście;
- również wtedy, gdy podczas wykonywania kodu wystąpi wyjątek.

Przykładowe zastosowania:

| Zasób / operacja | Co zarządzamy? |
| - | - |
| File | Otwarcie i zamknięcie pliku |
| Database connection | Otwarcie i zamknięcie połączenia |
| Database transaction | Commit lub rollback |
| Lock | Acquire i release |
| Temporary resources | Utworzenie i sprzątanie |

Kluczowa koncepcja: resource lifecycle management.

## 8. Instrukcja with

Prawdopodobnie kojarzysz już składnię:

```python
with open("data.txt") as file:
    content = file.read()
```

Ale na razie interesuje nas mechanizm, nie pliki.

Instrukcja `with` korzysta z protokołu context managera.

Obiekt musi implementować dwie metody:
`__enter__()__exit__()`

Ich odpowiedzialności:

`__enter__()`:
- Uruchamiana przy wejściu do kontekstu.
- Przygotowuje zasób.
- Jej wartość zwracana jest przypisywana do zmiennej po as.

`__exit__()`:
- Uruchamiana przy opuszczaniu kontekstu.
- Odpowiada za sprzątanie.
- Wykonywana również wtedy, gdy wewnątrz `with` wystąpi wyjątek.

## 9. Co właściwie robi Python?
Rozważmy taki przykład:

```python
with resource as item:
    process(item)
```

### W uproszczeniu Python wykonuje następującą sekwencję:
- 1. Wywołuje `resource.__enter__()`.
- 2. Przypisuje zwróconą wartość do `item`.
- 3. Wykonuje blok `with`.
- 4. Wywołuje `resource.__exit__()` przy opuszczaniu bloku.

Ważny szczegół: `__exit__()` otrzymuje informacje o wyjątku, jeżeli taki wystąpił.

Jego sygnatura:
```python
__exit__(self, exc_type, exc_value, traceback)
```

Parametry:
| Parametr | Znaczenie |
| - | - |
| exc_type | Klasa wyjątku |
| exc_value |	Instancja wyjątku |
| traceback |	Informacje o miejscu wystąpienia wyjątku |

Jeżeli wyjątek nie wystąpił, wszystkie trzy wartości są None.

Istotna właściwość: `__exit__()` może zdecydować, czy wyjątek zostanie dalej propagowany.
- Zwraca `False` lub `None` → wyjątek jest propagowany.
- Zwraca `True` → wyjątek zostaje stłumiony (suppressed).

**To bardzo ważny mechanizm. Context manager nie tylko sprząta zasoby. Może również uczestniczyć w obsłudze wyjątków.**

## 10. Ręczne zarządzanie vs with
Wyobraź sobie, że musisz przygotować zasób, wykonać operację i zagwarantować jego zwolnienie.

Bez context managera musisz samodzielnie zadbać o odpowiednią strukturę `try`/`finally`.

Z with Python zarządza cyklem życia zasobu zgodnie z protokołem context managera.

To nie jest wyłącznie skrócenie składni. To standaryzacja zarządzania zasobami.

## 11. contextlib

### 11.1. Dlaczego istnieje contextlib?

Do tej pory implementowaliśmy context manager przez klasę i dwie metody:

```python
__enter__()
__exit__()
```

To klasyczny sposób implementacji protokołu.

#### Python oferuje jednak alternatywę: `contextlib`.

Jest to standardowy moduł biblioteki Pythona zawierający narzędzia do tworzenia i zarządzania context managerami.

Jednym z najważniejszych jest:

```python
from contextlib import contextmanager
```

Pozwala on tworzyć context managery przy użyciu funkcji i yield, zamiast ręcznego implementowania klasy.

#### Zwróć uwagę na podobieństwo do generatorów, które poznaliśmy w Module 07.

To nie jest przypadkowe. `@contextmanager` wykorzystuje mechanizm generatorów.

### 11.2. Najpierw ustalmy jeden model działania `@contextmanager`

Weźmy minimalny przykład:

```python
from contextlib import contextmanager

@contextmanager
def transaction():
    print("BEGIN")

    yield "transaction_id_123"

    print("COMMIT")
```

Użycie
```python
with transaction() as tx:
    print(f"Processing {tx}")
```

Sekwencja wykonania:

| Krok | Co się dzieje? |
| - | - |
| 1	 | Wywołanie `transaction()` tworzy generator |
| 2	 | `contextlib` rozpoczyna jego wykonanie |
| 3	 | Generator drukuje `BEGIN`
| 4	 | `yield` przekazuje wartość `"transaction_id_123"` |
| 5	 | Wartość trafia do `tx`
| 6	 | Generator zostaje zawieszony |
| 7	 | Wykonuje się blok `with`
| 8	 | `contextlib` wznawia generator |
| 9	 | Generator wykonuje `print("COMMIT")` |
| 10 | 	Generator kończy działanie |

Output:
```
BEGIN
Processing transaction_id_123
COMMIT
```

Najważniejsza rzecz:

`yield` w context managerze jest punktem granicznym pomiędzy wejściem do kontekstu a wyjściem z niego.
Nie jest odpowiednikiem zwykłego return

### 11.3. Jak generator otrzymuje wyjątek?

W class-based context managerze mieliśmy:

```python
def __exit__(self, exc_type, exc_value, traceback):
    ...
```
Czyli Python jawnie przekazuje trzy informacje o wyjątku.

W generatorowym context managerze mechanizm jest inny.

Rozważ:

```python
@contextmanager
def transaction():
    print("BEGIN")

    try:
        yield "transaction_id_123"
    except ValueError as error:
        print("ROLLBACK")
        raise
    else:
        print("COMMIT")
```
Zwróć uwagę na:
```python
except ValueError as error:
```

To jest dokładnie narzędzie, którego szukałeś.

`error` jest instancją wyjątku. Możesz ją analizować, tak samo jak exc_value w poprzednim modelu.

Nie musisz tworzyć żadnej dodatkowej klasy ani ponownie wywoływać `ValueError`.

Co robi `contextlib`?

Kiedy wewnątrz `with` wystąpi wyjątek, `contextlib` przekazuje go do generatora w miejscu `yield`.

W uproszczeniu:

```
with block
    |
    | ValueError occurs
    |
    v
contextlib
    |
    | injects exception at yield
    |
    v
generator
    |
    v
except ValueError as error
```

To właśnie dlatego `try`/`except` wokół `yield` może przechwycić wyjątek powstały w kodzie korzystającym z context managera.

### 11.4. Dlaczego `raise` bez argumentów?

Masz trzy możliwości:

| Instrukcja |	Znaczenie |
| - | - |
| `print(error)` |	Wyświetla komunikat wyjątku |
| `raise`	| Ponownie zgłasza aktualnie obsługiwany wyjątek |
| `raise ValueError("...")` |	Tworzy i zgłasza nowy wyjątek |

Nas interesuje druga możliwość.
```python
except ValueError as error:
    print("ROLLBACK")
    raise
```

Nie tworzymy nowego wyjątku. Nie musimy nawet używać zmiennej error, jeżeli nie potrzebujemy analizować jego zawartości.

Samo `raise` ponownie zgłasza aktualnie obsługiwany wyjątek, zachowując jego tożsamość i pierwotny kontekst tracebacka.

### 11.5. Teraz uporządkujmy output

Dla poprawionej implementacji i takiego kodu:

```python
with transaction() as tx:
    print(f"Processing {tx}")
    raise ValueError("Invalid transaction")

print("Finished")

# BEGIN
# Processing transaction_id_123
# ROLLBACK
# Traceback (most recent call last):
#   ...
# ValueError: Invalid transaction
```

`Finished` nie zostanie wykonane.

W przypadku poprawnego wykonania bloku:

```python
with transaction() as tx:
    print(f"Processing {tx}")

print("Finished")

# BEGIN
# Processing transaction_id_123
# COMMIT
# Finished
```

*Zauważ: traceback nie jest komunikatem generowanym przez print(). Jest generowany przez Pythona, kiedy nieobsłużony wyjątek dociera do końca przepływu wykonania.*

## 12. `@contextmanager` i otwieranie bloku

Dekorator `@contextmanager` przekształca funkcję generatorową w context manager.

Sam dekorator nie wykonuje jeszcze kodu generatora.

Dopiero

```python
with transaction() as tx:
```

powoduje wywołanie mechanizmu wejścia do kontekstu, który uruchamia generator aż do pierwszego yield.

```

@contextmanager
       |
       v
Generator function
       |
       v
Context manager object
       |
       v
with -> __enter__()
       |
       v
Generator runs until yield
       |
       v
Execute with block
       |
       v
with -> __exit__()
       |
       v
Resume generator / inject exception
```

## 13. as `error`:

```python
except ValueError as error:
    print("ROLLBACK")
    raise
```

Zmienna `error` jest przypisana, ale nigdzie nie jest odczytywana.

Bare `raise` nie korzysta z tej zmiennej. Python zna aktualnie obsługiwany wyjątek i potrafi go ponownie zgłosić bez jawnego wskazywania instancji.

Możesz napisać:

```python
except ValueError as error:
    print(error)
    print("ROLLBACK")
    raise
```

Wtedy `error` jest wykorzystywany.

Ale jeżeli nie potrzebujesz analizować komunikatu wyjątku, jeszcze lepszy zapis to:

```python
except ValueError:
    print("ROLLBACK")
    raise
```