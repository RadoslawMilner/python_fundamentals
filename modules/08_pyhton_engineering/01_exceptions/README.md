# Module 08.1 — Wyjątki (Exceptions)

Wyjątki opisują sytuacje, w których normalne wykonanie instrukcji nie może być kontynuowane w zwykły sposób. Python przerywa bieżący fragment kodu i szuka miejsca, które potrafi obsłużyć dany rodzaj wyjątku.

Ten podmoduł wprowadza obsługę wyjątków jako część przepływu sterowania. Przyda się to w kolejnych tematach: context managerach, plikach, JSON i integracjach z zewnętrznymi systemami.

## 1. Wyjątek jako obiekt i sygnał sterujący

Wyjątek jest obiektem konkretnej klasy. Klasa określa rodzaj problemu, a instancja może nieść dodatkowe informacje, zwykle w postaci komunikatu.

```python
error = ValueError("quantity must be positive")
type(error)
# <class 'ValueError'>
str(error)
# 'quantity must be positive'
```

Samo utworzenie obiektu wyjątku nie przerywa wykonania. Do zgłoszenia służy `raise`:

```python
raise ValueError("quantity must be positive")
```

Po `raise` Python nie wykonuje kolejnych instrukcji w bieżącym bloku. Przechodzi do obsługi wyjątku albo przekazuje go wyżej.

## 2. Jak wyjątek przechodzi przez program

Załóżmy, że jedna funkcja wywołuje drugą:

```python
def parse_quantity(raw_value):
    return int(raw_value)


def create_order(raw_value):
    quantity = parse_quantity(raw_value)
    return {"quantity": quantity}
```

Jeżeli `int()` nie może przekonwertować wartości, zgłasza wyjątek. `parse_quantity()` nie ma handlera, więc wyjątek przechodzi do `create_order()`. Jeśli tam również nie ma pasującego `except`, przechodzi do miejsca wywołania `create_order()`.

Python szuka handlera w następującej kolejności:

1. sprawdza pasujące bloki `except` w bieżącym i otaczających blokach `try`;
2. jeśli nie znajduje handlera w bieżącej funkcji, przekazuje wyjątek do funkcji wywołującej;
3. powtarza wyszukiwanie w górę stosu wywołań;
4. jeśli handlera nie ma, kończy wykonanie programu z tracebackiem.

Traceback pokazuje drogę, którą wyjątek przeszedł przez wywołania funkcji. Pomaga znaleźć miejsce zgłoszenia oraz miejsca, które doprowadziły do tego wywołania.

## 3. `try`, `except`, `else` i `finally`

```python
try:
    result = int(raw_value)
except ValueError as error:
    print(f"Invalid integer: {error}")
else:
    print(f"Parsed value: {result}")
finally:
    print("Conversion attempt finished")
```

Każda część ma określoną rolę:

| Blok | Kiedy się wykonuje? | Do czego służy? |
| --- | --- | --- |
| `try` | Zawsze na początku | Zawiera kod, który może zgłosić obsługiwany wyjątek. |
| `except` | Gdy wyjątek pasuje do wskazanego typu | Obsługuje konkretny rodzaj problemu. |
| `else` | Gdy blok `try` zakończy się bez wyjątku | Zawiera dalszy kod zależny od powodzenia operacji. |
| `finally` | Przy zwykłym wyjściu, wyjątku i `return` | Wykonuje czynności kończące, na przykład sprzątanie. |

`except` obejmuje wyjątki zgłoszone w bloku `try`, w tym wyjątki z wywołanych tam funkcji, jeśli propagują się do tego bloku. Kod w `else` nie jest chroniony przez te same bloki `except`; wyjątek zgłoszony w `else` może zostać obsłużony przez handler wyżej w stosie.

`finally` wykona się przed przekazaniem wyjątku dalej i przed zwróceniem wartości z `try` lub `except`:

```python
def get_value():
    try:
        return 42
    finally:
        print("cleanup")
```

Funkcja wypisze `cleanup`, a następnie zwróci `42`. Unikaj `return` w bloku `finally`: może zastąpić wcześniejszy wynik albo ukryć wyjątek, który miał być przekazany dalej.

## 4. `TypeError` i `ValueError`

Te wyjątki opisują dwa różne rodzaje niezgodności:

- `TypeError` — typ obiektu nie pasuje do operacji;
- `ValueError` — typ jest akceptowany, ale konkretna wartość nie pasuje do operacji.

```python
len(12)       # TypeError: liczba nie jest obsługiwana przez len()
int("abc")    # ValueError: napis jest poprawnym typem argumentu, ale nie opisuje liczby całkowitej
```

Przy projektowaniu funkcji użyj `TypeError`, gdy argument ma niewłaściwy rodzaj. `ValueError` pasuje, gdy rodzaj argumentu jest właściwy, a jego wartość łamie wymagania funkcji.

## 5. Wiele wyjątków i wybór handlera

Możesz obsłużyć różne wyjątki osobnymi blokami:

```python
try:
    number = int(raw_value)
except TypeError:
    print("A value of an unsupported type was supplied")
except ValueError:
    print("The text does not represent an integer")
```

Jeżeli kilka typów wymaga identycznej reakcji, możesz podać je w krotce:

```python
try:
    number = int(raw_value)
except (TypeError, ValueError) as error:
    print(f"Cannot convert value: {error}")
```

Python sprawdza handlery w kolejności ich zapisania i wykonuje pierwszy pasujący. Dlatego typy bardziej szczegółowe umieszczaj przed ich klasami bazowymi:

```python
try:
    perform_operation()
except SpecificOperationError:
    handle_specific_case()
except OperationError:
    handle_other_operation_case()
```

Jeśli klasa bazowa pojawi się pierwsza, może przechwycić także jej podklasy. Późniejsze, bardziej szczegółowe bloki nie zostaną wtedy osiągnięte.

## 6. Hierarchia wyjątków

Wyjątki w Pythonie są klasami i mogą dziedziczyć po innych klasach. Handler klasy bazowej pasuje również do jej podklas.

Uproszczony fragment hierarchii wygląda tak:

```text
BaseException
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
└── Exception
    ├── ValueError
    ├── TypeError
    ├── LookupError
    └── OSError
```

Większość wyjątków aplikacyjnych dziedziczy po `Exception`. `KeyboardInterrupt`, `SystemExit` i `GeneratorExit` są bezpośrednimi podklasami `BaseException`; zwykły `except Exception` ich nie przechwytuje. Zwykle nie należy łapać `BaseException`, ponieważ mogłoby to przechwycić sygnały służące do przerwania lub zakończenia programu.

## 7. Zgłaszanie wyjątków przez `raise`

`raise` zgłasza wyjątek i przerywa zwykłe wykonanie bieżącego bloku:

```python
def set_page_size(size):
    if size <= 0:
        raise ValueError("page size must be greater than zero")
    return size
```

`return` przekazuje wynik funkcji. `raise` sygnalizuje, że funkcja nie może wykonać swojej operacji zgodnie z jej wymaganiami. Nie zastępują się wzajemnie.

Wewnątrz `except` samotne `raise` zgłasza ponownie aktualnie obsługiwany wyjątek:

```python
try:
    read_configuration()
except OSError:
    log_failure()
    raise
```

To pozwala wykonać lokalną reakcję, a potem zachować propagację wyjątku. Używaj samotnego `raise`, gdy chcesz przekazać dalej ten sam wyjątek.

## 8. Własne wyjątki

Własny typ wyjątku jest przydatny, gdy kod wywołujący powinien rozróżnić konkretny problem domenowy od wyjątków technicznych lub innych błędów wejścia.

```python
class OrderError(Exception):
    pass


class InvalidQuantityError(OrderError):
    pass
```

Podklasy pozwalają obsłużyć jeden przypadek szczegółowo albo przechwycić całą rodzinę błędów:

```python
try:
    submit_order()
except InvalidQuantityError:
    show_quantity_message()
except OrderError:
    show_general_order_message()
```

Zwykle własne wyjątki dziedziczą po `Exception`. Nazwa zakończona słowem `Error` jest powszechną konwencją. Twórz typy, gdy niosą użyteczne rozróżnienie dla kodu wywołującego; nie trzeba tworzyć nowej klasy dla każdej odmiany komunikatu.

## 9. Propagacja i łańcuch wyjątków

Wyjątek może przejść przez kilka funkcji, zanim zostanie obsłużony. Funkcja pośrednia nie musi go przechwytywać, jeżeli nie potrafi sensownie zareagować. Czasem niższa warstwa zgłasza wyjątek techniczny, a wyższa chce przekazać problem w terminach swojej domeny.

`raise ... from ...` zapisuje jawną przyczynę:

```python
class ConfigurationError(Exception):
    pass


def parse_port(raw_value):
    try:
        return int(raw_value)
    except (TypeError, ValueError) as cause:
        raise ConfigurationError("port must be an integer") from cause
```

W takim przypadku:

- `ConfigurationError` jest wyjątkiem przekazanym kodowi wywołującemu;
- oryginalny `TypeError` lub `ValueError` pozostaje dostępny jako `__cause__`;
- traceback pokazuje, że nowy wyjątek powstał z powodu poprzedniego.

Jeżeli w bloku `except` zgłosisz nowy wyjątek bez `from`, Python zapisze poprzedni jako `__context__`. Traceback pokaże, że nowy wyjątek pojawił się podczas obsługi wcześniejszego.

`raise NewError(...) from None` ukrywa wyświetlanie kontekstu w tracebacku. Używaj tego tylko wtedy, gdy szczegóły pierwotnego wyjątku nie powinny być prezentowane na danej granicy programu. Kontekst może nadal być dostępny w `__context__`; zmienia się jego prezentacja w tracebacku.

## 10. Praktyczne zasady obsługi błędów

- Łap tylko wyjątki, na które potrafisz zareagować.
- Ograniczaj zakres bloku `try` do operacji, która może zgłosić oczekiwany wyjątek.
- Nie używaj pustego `except:` ani `except BaseException` do zwykłej obsługi błędów.
- Nie ignoruj wyjątku przez `pass`, jeśli utrata informacji utrudni diagnozę lub zmieni zachowanie programu.
- Nie zwracaj `None` za każdym razem, gdy coś się nie uda. Wybierz wynik albo wyjątek świadomie, tak by kod wywołujący mógł odróżnić powodzenie od niepowodzenia.
- Nie przechwytuj szerokiego `Exception` tylko po to, by program wyglądał na działający. Jeśli potrzebujesz granicznego handlera do logowania lub raportowania, rozważ ponowne zgłoszenie wyjątku.
- Przy zwykłym wyborze między poprawnymi ścieżkami używaj warunków, gdy są czytelniejsze. W podejściu EAFP wykonujesz operację i obsługujesz konkretny wyjątek, gdy sama operacja najlepiej sprawdza, czy może się udać.

## 11. Powiązanie z pozostałą częścią kursu

W poprzednich modułach funkcje i ich wywołania wprowadziły stos wykonania. Propagacja wyjątku wykorzystuje tę samą drogę wywołań, ale przekazuje sterowanie do pasującego handlera.

W Module 06 pojawiło się EAFP: wykonaj operację i obsłuż konkretny wyjątek, jeśli operacja się nie powiedzie. Ten moduł rozwija mechanikę stojącą za takim podejściem.

W Module 08.2 context managery wykorzystują informację o wyjątku podczas opuszczania bloku `with`, między innymi do sprzątania zasobów. W Module 08.3 operacje na plikach mogą zgłaszać wyjątki związane z plikami, ścieżkami i uprawnieniami.