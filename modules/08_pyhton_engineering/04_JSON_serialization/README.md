# Module 08.4 — JSON & Serialization

JSON (JavaScript Object Notation) jest tekstowym formatem reprezentacji danych. 

Nie jest strukturą danych Pythona, chociaż wiele jego struktur ma bezpośrednie odpowiedniki w Pythonie.

## 1. Porównanie struktur

JSON:

```JSON
{
    "name": "Alice",
    "age": 30,
    "active": true,
    "balance": null,
    "skills": ["Python", "SQL"],
    "address": {
        "city": "London",
        "country": "UK"
    }
}
```

Python:

```python

{
    'name': 'Alice',
    'age': 30,
    'active': True,
    'balance': None,
    'skills': ['Python', 'SQL'],
    'address': {
        'city': 'London',
        'country': 'UK'
    }
}
```

**JSON jest formatem reprezentacji danych, a nie kopią struktur danych konkretnego języka programowania.**

## 2. JSON ma ograniczony zestaw typów.

### 2.1 Przykładowe mapowanie:

| `Python` |	JSON |	Po deserializacji |
|-|-|-|
| `dict` |	object |	`dict` |
| `list` |	array |	`list` |
| `tuple` |	array |	`list` |
| `str` |	string |	`str` |
| `int` |	number |	`int` |
| `float` |	number |	`int` lub `float`, zależnie od zapisu |
| `bool` |	true/false |	``bool`` |
| `None` |	null |	`None` |
| `set` |	brak | natywnego odpowiednika	wymaga własnego rozwiązania |

Warto zauważyć różnicę między `tuple` a `set`:
- `tuple` zostanie automatycznie zserializowany jako JSON array, ale wróci jako `list`.
- `set` domyślnie nie jest obsługiwany przez `json.dumps()`.

Zwróć uwagę:
- JSON wymaga podwójnych cudzysłowów dla nazw kluczy i stringów.
- JSON nie posiada `tuple`, `set` ani `bytes`.
- JSON nie posiada `None`, `True` ani `False` — używa własnych reprezentacji.

### 2.2 Dlaczego `tuple` jest obsługiwany, a `set` nie?

JSON posiada dwa typy kolekcji:
- object — kolekcja par klucz-wartość;
- array — uporządkowana sekwencja wartości.

Pythonowy `tuple` i `list` są uporządkowanymi sekwencjami. Można więc naturalnie odwzorować je na JSON array.

Natomiast `set` ma inne właściwości:

| Właściwość |	`list` |	`tuple` |	`set` |
|-|-|-|-|
| Zachowuje kolejność |	Tak	| Tak |	Nie gwarantuje |
| Indeksowanie |	Tak |	Tak	| Nie |
| Duplikaty |	Tak |	Tak	| Nie |
| Mutowalność |	Tak |	Nie	| Tak |

JSON array zachowuje kolejność i dopuszcza duplikaty.

Dlatego automatyczne odwzorowanie `set` na array wiązałoby się z decyzją o reprezentacji danych, której serializator nie podejmuje domyślnie.

Przykładowo:

```python
{1, 2, 3}
```

można przedstawić jako:

```python
[1, 2, 3]
```

Ale JSON nie będzie już wiedział, że pierwotna kolekcja:
- nie dopuszczała duplikatów;
- nie gwarantowała kolejności;
- była Pythonowym `set`.

To jest właśnie problem zachowania semantyki typu.

## 3. Python `json` module

| Funkcja |	Kierunek |
|-|-|
| `json.dumps()` |	Python object → JSON string |
| `json.loads()` |	JSON string → Python object |
| `json.dump()` |	Python object → JSON file |
| `json.load()` |	JSON file → Python object |

### 3.1. Serialization — `json.dumps()`

```python
import json

data = {
    'name': 'Alice',
    'age': 30,
    'active': True,
    'balance': None,
    'skills': ['Python', 'SQL']
}

json_string = json.dumps(data)

print(json_string)
# {"name": "Alice", "age": 30, "active": true, "balance": null, "skills": ["Python", "SQL"]}
print(type(json_string).__name__)
# str
```

`json.dumps()`:
- przyjmuje obiekt Pythona;
- konwertuje go do reprezentacji JSON;
- zwraca zwykły Pythonowy `str`.

### 3.2. Deserialization — `json.loads()`

```python
import json

json_string = '{"name": "Alice", "age": 30, "active": true, "balance": null}'

data = json.loads(json_string)

print(data)
# {'name': 'Alice', 'age': 30, 'active': True, 'balance': None}
print(type(data).__name__)
# dict
print(type(data['active']).__name__)
# bool
print(type(data['balance']).__name__)
# NoneType
```

`json.loads()`:
- przyjmuje JSON string;
- parsuje jego zawartość;
- tworzy odpowiadające struktury Pythona.

**UWAGA: `json.loads()` zachowuje ostatnią wartość dla powtarzającego się klucza.**

Np. Pierwsze `'id': 1` zostaje zastąpione przez `'id': 2`

### 3.3. Istotne rozróżnienie

Nie myl tych funkcji:

| Funkcja   |    | Wejście        |    | Wyjście       |
|-|-|-|-|-|
| `dumps()` | -> |	Python object | -> | JSON `str`    |
| `loads()` | -> |	JSON `str`    | -> | Python object |

### 3.4. `default` parameter

Pythonowy `json.dumps()` posiada parametr `default`.

Pozwala on określić, jak serializator ma obsłużyć obiekt, którego nie potrafi domyślnie zserializować.

Przykład:

```python
import json

data = {
    'name': 'Alice',
    'tags': {'python', 'data'}
}

def serialize_custom(value):
    if isinstance(value, set):
        return list(value)

    raise TypeError(f'Unsupported type: {type(value).__name__}')

serialized = json.dumps(data, default=serialize_custom)

print(serialized)
```

Mechanizm:
1. Serializator napotyka obiekt `set`.
2. Nie potrafi go obsłużyć domyślnie.
3. Wywołuje przekazaną funkcję `serialize_custom(value)`.
4. Funkcja zwraca `list`.
5. Serializator przetwarza zwróconą listę jako JSON array.

Zwróć uwagę na `raise TypeError` — to ważne, ponieważ nie chcemy po cichu akceptować nieobsługiwanych typów.

#### Jak działa `default=`

Warto doprecyzować jedną rzecz: `default` nie jest callbackiem wywoływanym dla każdej wartości.

Encoder najpierw próbuje obsłużyć wartość samodzielnie. Dopiero gdy napotka typ, którego nie obsługuje, wywołuje przekazaną funkcję.

Przykład:

| Wartość	| Obsługa |
|-|-|
| `'transaction'`	| Bezpośrednio przez JSON encoder |
| `datetime(...)`	| Przez `serialize_custom()` |
| Wynik `isoformat()` |	Ponownie przez JSON encoder jako `str` |

## 4. `json.dump()` and `json.load()`

### 4.1. `json.dump()`

```python
import json

data = {
    'name': 'Alice',
    'age': 30,
    'active': True
}

with open('user.json', 'w', encoding='utf-8') as file:
    json.dump(data, file, indent=4)
```

`json.dump()`:
- przyjmuje obiekt Pythona;
- serializuje go;
- zapisuje JSON bezpośrednio do przekazanego obiektu plikowego.

Nie zwraca JSON stringa. Zapisuje dane do pliku.

### 4.2. `json.load()`

```python
with open('user.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

print(data)
print(type(data).__name__)
```

`json.load()`:
- przyjmuje obiekt plikowy;
- odczytuje i parsuje zawartość JSON;
- zwraca natywną strukturę Pythona.

### 4.3. Porównanie czterech funkcji

| Funkcja	| Wejście	| Wyjście |
|-|-|-|
| `dumps()` |	Python object	JSON | string |
| `loads()` |	JSON string	Python | object |
| `dump()` |	Python object + file | Zapis do pliku |
| `load()` |	File	| Python object |

## 5. wyjątek: `JSONDecodeError`

### 5.1. Atrybuty `JSONDecodeError`

| Atrybut |	Znaczenie |
|-|-|
| `msg` |	Komunikat opisujący błąd parsowania |
| `pos` |	Indeks znaku, przy którym parser wykrył błąd |
| `lineno` |	Numer linii, w której wystąpił błąd |
| `colno` |	Numer kolumny, w której wystąpił błąd |

`pos` to pozycja w tekście JSON, w której parser napotkał problem.

Dodatkowo:
- `pos` jest indeksem liczonym od zera;
- `lineno` i `colno` są liczone od jedynki.

Przykładowo:

```python
except json.JSONDecodeError as error:
    print(error.msg)
    print(error.pos)
    print(error.lineno)
    print(error.colno)
```

### 5.2. Czy `json.dumps()` może zgłosić `JSONDecodeError`?

W normalnym użyciu — nie -> Dlaczego? Spójrz na kierunek przepływu:

#### Serialization - `dumps()`
```text
Python object -> JSON string
Mozliwe problemy: nieobsługiwany typ, nieprawidłowa wartość
```

#### Deserialization - `loads()`
```text
JSON string -> Python object
Mozliwy problem: niepoprawna składnia JSON
```

`JSONDecodeError` dotyczy parsowania JSON, czyli deserializacji.

Przykład:

```python
json.loads('{"name": "Alice"')
```

Tutaj brakuje zamykającego nawiasu. Parser nie może zinterpretować dokumentu.

Natomiast:

```python
json.dumps({'tags': {'python', 'data'}})
```

nie parsuje żadnego JSON. Próbuje zserializować Pythonowy obiekt. Problemem jest `set`, więc otrzymujemy `TypeError`.

### 5.3. Czy `json.loads()` może zgłosić `TypeError`?

Tak. I to jest ważny szczegół.

`json.loads()` oczekuje argumentu typu:
- `str`,
- `bytes`,
- `bytearray`.

Przykładowo:

```python
json.loads('{"name": "Alice"}')  # OK
json.loads(b'{"name": "Alice"}') # OK

json.loads(123)                  # TypeError
json.loads(None)                 # TypeError
```

Zauważ różnicę:

```python
json.loads('{"name": "Alice"')  # JSONDecodeError
json.loads(123)                 # TypeError
```

W pierwszym przypadku argument ma odpowiedni typ, ale zawiera niepoprawny JSON.

W drugim przypadku sam argument ma nieodpowiedni typ.

To dokładnie analogia do wcześniejszej nauki:
- `ValueError` — typ argumentu jest odpowiedni, ale jego wartość jest nieprawidłowa.
- `TypeError` — operacja otrzymała argument nieodpowiedniego typu.

### 5.4. Serialization vs deserialization errors

Podsumujmy:

| Operacja | Problem |	Wyjątek |
|-|-|-|
| `json.dumps()` |	`set` bez custom serializer |	`TypeError` |
| `json.dumps()` |	`NaN` przy `allow_nan=False`	| `ValueError` |
| `json.loads()` |	Niepoprawna składnia JSON	| `JSONDecodeError` |
| `json.loads()` |	Argument typu `int` lub `None` | `TypeError` |

Warto też zapamiętać:

```python
issubclass(json.JSONDecodeError, ValueError)  # True
```

`JSONDecodeError` dziedziczy po `ValueError`.

### 5.5. Najważniejszy model mentalny

Nie klasyfikuj wyjątków wyłącznie na podstawie nazwy funkcji. Patrz na to, jaka operacja jest wykonywana i co jest nieprawidłowe.
- Serialization: Python → JSON.
- Deserialization: JSON → Python.
- `TypeError`: nieodpowiedni typ wejściowy lub nieobsługiwany obiekt.
- `ValueError` / `JSONDecodeError`: nieprawidłowa wartość lub składnia.

### Kluczowe jest:

Rozróżnienie między poprawnym tekstem JSON a zwykłym tekstem, który Python potrafi zinterpretować jako wartość.

`json.loads()` nie próbuje konwertować dowolnego tekstu na obiekt Pythona. Oczekuje tekstu zawierającego kompletną, poprawną składniowo wartość JSON.

### 5.6. Przykłady:

| Input | Poprawny JSON? | Wynik |
|-|-|-|
| `'string'` | 	Nie	| `JSONDecodeError` |
| `''` | Nie | `JSONDecodeError` |
| `'()'` | Nie | `JSONDecodeError` |
| `'123'` | Tak | `123` `(int)` |
| `'{}'` | Tak | `{}` `(dict)` |
| `'[]'` | Tak | `[]` `(list)` |

Dlaczego?

JSON ma własną składnię i zestaw typów:
- String: `"string"` — wymaga podwójnych cudzysłowów.
- Number: `123`
- Object: `{"name": "John"}`
- Array: `[1, 2, 3]`
- Boolean: `true`, `false`
- Null: `null`

Zatem

```python
json.loads('"string"')  # 'string'
json.loads('123')       # 123
json.loads('{}')        # {}
json.loads('[]')        # []
json.loads('null')      # None
json.loads('true')      # True
```

Zwróć uwagę na pierwszy przykład: zewnętrzne apostrofy to delimitery stringa Pythona. Wewnątrz znajduje się tekst `"string"`, który zawiera wymagane przez JSON podwójne cudzysłowy.

### Ważna konsekwencja

JSON nie jest składnią Pythona.

Przykładowo:

```python
json.loads('True')  # JSONDecodeError
json.loads('None')  # JSONDecodeError
json.loads('False') # JSONDecodeError
```

JSON wymaga odpowiednio `true`, `null` i `false`.

Mechanizm: `json.loads()` uruchamia parser JSON. Parser sprawdza składnię wejściowego tekstu, a następnie buduje odpowiadającą jej strukturę danych Pythona. Nie wykonuje konwersji na zasadzie:

`str` → `string`

`123` → `int`

 dla dowolnego tekstu.
 
 Zwraca błąd, jeśli tekst nie spełnia gramatyki JSON.

 ## 6. Unicode encoding

```python
data = {
    'name': 'Radosław',
    'city': 'Łódź',
    'language': 'Python'
}

default_json = json.dumps(data)
unicode_json = json.dumps(data, ensure_ascii=False)

print(default_json)
{
    "name": "Rados\u0142aw",
    "city": "\u0141\u00f3d\u017a",
    "language": "Python"
}
print(unicode_json)
{
    "name": "Radosław",
    "city": "Łódź",
    "language": "Python"
}
```

### 6.1. Czy oba wyniki są poprawnym JSON-em?

Tak. Oba wywołania generują poprawny JSON i oba zachowują te same dane.

Domyślnie ensure_ascii=True (nie False).

```python
default_json = json.dumps(data)
```

Przykładowy wynik:

```python
{
    "name": "Rados\u0142aw",
    "city": "\u0141\u00f3d\u017a",
    "language": "Python"
}
```

Natomiast:

```python
unicode_json = json.dumps(data, ensure_ascii=False)
```

Wynik:

```JSON
{
    "name": "Radosław",
    "city": "Łódź",
    "language": "Python"
}
```

Różni się reprezentacja tekstowa, nie wartości.

### 6.2. Co oznacza `ensure_ascii`?

Dokumentacja mówi: "All non-ASCII characters are escaped."

Przy `ensure_ascii=True` znaki spoza ASCII są reprezentowane za pomocą sekwencji Unicode `\uXXXX`.

Przykładowo:

| Znak |	Unicode code point | JSON escape |
|-|-|-|
| `ł` |	U+0142 | `\u0142` |
| `Ł` |	U+0141 | `\u0141` |
| `ó` |	U+00F3 | `\u00f3` |
| `ź` |	U+017A | `\u017a` |

To nie jest zamiana znaków na znaki zapytania. To alternatywna reprezentacja tego samego znaku.

Przykład:

```python
json.loads('"\\u0142"') == 'ł'
# True
```

Parser JSON odczytuje sekwencję `\u0142` i odtwarza znak `ł`.

### 6.3. A co z quotation mark, reverse solidus i control characters?

Są to znaki, które wymagają escaping w składni JSON, niezależnie od wartości `ensure_ascii`.

Przykłady:

| Znak | 	Reprezentacja JSON |
|-|-|
| `"` |	`\"` |
| `\`	| `\\` |
| Newline |	`\n` |
| Tab |	`\t` |
| Carriage return |	`\r` |

Dlaczego?

JSON używa podwójnych cudzysłowów do delimitowania stringów.

Przykładowo, taki JSON byłby niepoprawny:

```JSON
{"name": "John "Developer""}
```

Cudzysłowy wewnątrz wartości muszą zostać escaped:

```JSON
{"name": "John \"Developer\""}
```

Natomiast polskie znaki nie naruszają składni JSON. Nie wymagają escaping. `ensure_ascii=True` po prostu wybiera ich zapis w postaci sekwencji Unicode.

### 6.4. Trzy różne poziomy, które warto rozdzielać

1. Poziom 1 — Unicode

Znak `ł` ma code point U+0142.

2. Poziom 2 — JSON representation
- `ensure_ascii=True`: `\u0142`
- `ensure_ascii=False`: `ł`

3. Poziom 3 — File encoding

Przy zapisie pliku UTF-8 znak `ł` zostaje zapisany jako odpowiednie bajty UTF-8.

`ensure_ascii` i `encoding='utf-8'` rozwiązują dwa różne problemy.

Wniosek: `ensure_ascii` kontroluje sposób reprezentowania znaków Unicode w tekście JSON. Nie zmienia samych danych ani nie określa kodowania pliku.

## 7. Identify exceptions

### 7.1 Trailing comma

```python
{"name": "John",}
```

To jest poprawna składnia Pythona.

Python dopuszcza trailing comma w strukturach takich jak dict, list, tuple i wywołania funkcji.

Natomiast:

```python
json.loads('{"name": "John",}')
```

zwraca `JSONDecodeError`.

Dlaczego?

Ponieważ parser JSON nie parsuje składni Pythona. Parsuje tekst zgodnie ze specyfikacją JSON.

W JSON po ostatnim elemencie obiektu nie może występować przecinek.

Poprawny JSON:

```JSON
{
    "name": "John"
}
```

Niepoprawny JSON:

```JSON
{
    "name": "John",
}
```

Etap błędu: parsing / syntax validation.

Parser odczytuje kolejne tokeny JSON i po przecinku oczekuje następnej pary klucz-wartość. Zamiast niej napotyka zamykający nawias `}`.

## 8. Unikalność ID

Najważniejsze zagadnienia z tego ćwiczenia:
- walidacja pojedynczego rekordu vs walidacja całego zbioru;
- `set` do kontroli unikalności;
- `enumerate()` do uzyskiwania indeksów bez dodatkowego wyszukiwania;
- propagacja wyjątków i granice odpowiedzialności funkcji;
- agregowanie błędów walidacji.

## 9. `object_hook`

`json.loads()` domyślnie zamienia każdy JSON object na Pythonowy dict. Parametr `object_hook` pozwala przechwycić ten etap i zwrócić inny obiekt.

```python
import json
from datetime import datetime

payload = '''
{
    "id": 1,
    "created_at": {
        "__type__": "datetime",
        "value": "2026-12-17T10:30:00"
    }
}
'''

def decode_object(obj):
    if obj.get('__type__') == 'datetime':
        return datetime.fromisoformat(obj['value'])

    return obj


data = json.loads(payload, object_hook=decode_object)
print(data)
print(type(data))
print(type(data['created_at']))
```

Wynik:
- `type(data)` → `dict`
- `type(data['created_at'])` → `datetime`

### Ile razy wywoła się `decode_object()`?

`object_hook` nie obsługuje wyłącznie typów, których JSON nie potrafi natywnie zdeserializować.

Jest wywoływany dla każdego JSON object, który parser zamienia na `dict`.

W naszym przykładzie są dwa obiekty:
- zewnętrzny: `{"id": 1, "created_at": ...}`
- wewnętrzny: `{"__type__": "datetime", "value": ...}`

Funkcja zostanie więc wywołana dwa razy.

### Kolejność przetwarzania

Od wewnętrznego do zewnętrznego.

Parser najpierw deserializuje zawartość zagnieżdżonego obiektu. Dopiero potem przekazuje gotowy słownik do `object_hook`.

W efekcie:
1. Wewnętrzny `dict` zostaje przekazany do `decode_object()`.
2. Funkcja rozpoznaje znacznik i zwraca `datetime`.
3. Zewnętrzny `dict` zostaje zbudowany z już przetworzonym `datetime`.
4. Zewnętrzny `dict` trafia do `decode_object()`.

### Dlaczego `return obj`?

Ponieważ nie każdy JSON object ma reprezentować specjalny typ.

Dla zewnętrznego obiektu:
- nie ma znacznika `__type__`,
- nie zachodzi konwersja,
- zwracamy oryginalny słownik.

Istotna zasada: `object_hook` pozwala transformować słowniki podczas deserializacji, ale jeśli nie chcesz zmieniać danego obiektu, musisz go zwrócić.

## 10. `object_pairs_hook`

Standardowy parser JSON pozwala na powtarzające się klucze w obiekcie. Domyślnie zachowuje ostatnią wartość.

```python
import json

payload = '{"id": 1, "amount": 100, "id": 2}'

data = json.loads(payload)

print(data)
# {'id': 2, 'amount': 100}
```

Możesz jednak użyć `object_pairs_hook`, który zamiast `dict` otrzymuje listę par `(key, value)`.

```python
def inspect_pairs(pairs):
    print(pairs)
    return dict(pairs)


data = json.loads(payload, object_pairs_hook=inspect_pairs)
```

### Co otrzyma `inspect_pairs()`?

```python
[
    ('id', 1),
    ('amount', 100),
    ('id', 2)
]
```

To lista tuples, z których każda reprezentuje parę klucz–wartość.

Skąd tuple? Z kontraktu `object_pairs_hook` — dokumentacja określa argument jako listę par `(key, value)`. Nie musisz samodzielnie tworzyć tych tuples. Parser przekazuje je w tej postaci.

### Dlaczego można wykryć duplikaty?

Ponieważ `object_pairs_hook` otrzymuje wszystkie pary przed przekształceniem ich w `dict`.

W zwykłym `dict`:

```python
dict([
    ('id', 1),
    ('amount', 100),
    ('id', 2)
])
# {'id': 2, 'amount': 100}
```

Informacja o pierwszym wystąpieniu `'id'` zostaje utracona.

Możemy więc wykorzystać `object_pairs_hook` do walidacji:

```python
def inspect_pairs(pairs):
    result = {}

    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate key: {key}')
        result[key] = value

    return result
```

### `object_pairs_hook` i `object_hook`
Jeśli oba są ustawione, `object_pairs_hook` ma pierwszeństwo. `object_hook` nie zostanie wtedy wywołany.

To istotne rozróżnienie:

| Hook |	Otrzymuje |	Zastosowanie |
|-|-|-|
| `object_hook` |	`dict` |	Transformacja obiektów JSON |
| `object_pairs_hook` |	tuples list `(key, value)` | Kontrola par przed utworzeniem słownika, np. wykrywanie duplikatów |

## 11. JSON Schema validation

Do tej pory rozdzielaliśmy trzy etapy:
1. JSON parsing — czy tekst jest poprawnym JSON?
2. Schema validation — czy struktura i typy danych odpowiadają kontraktowi?
3. Business validation — czy wartości spełniają reguły biznesowe?

3rd-party Pythonowa biblioteka `jsonschema` pozwala realizować drugi etap.

`jsonschema` to implementacja standardu JSON Schema w Pythonie.

Ważne rozróżnienie:
| Element |	Rola |
|-|-|
| JSON | Format reprezentacji danych |
| JSON | Schema	Standard opisu struktury i ograniczeń danych |
| `jsonschema` | Pythonowa biblioteka implementująca ten standard |

JSON Schema nie jest częścią Pythona ani modułu json.

Standard pozwala opisać między innymi:
- wymagane właściwości obiektu;
- typy wartości;
- dozwolone wartości;
- minimalne i maksymalne wartości liczb;
- ograniczenia długości stringów;
- strukturę zagnieżdżonych obiektów i tablic;
- dodatkowe lub niedozwolone właściwości.

Dokumentacja:
- [`jsonschema` — oficjalna dokumentacja biblioteki](https://python-jsonschema.readthedocs.io/en/stable/?utm_source=chatgpt.com)
- [Understanding JSON Schema — dokumentacja standardu](https://json-schema.org/understanding-json-schema/reference?utm_source=chatgpt.com)

### 11.1. Instalacja

Jeśli korzystasz z virtual environment, najpierw aktywujesz środowisko, a następnie instalujesz pakiet.

```Bash
python3 -m venv path/to/venv
source path/to/venv/bin/activate
```

Bibliotekę instaluje się przez `pip`:

```Bash
python3 -m pip install jsonschema
```

Użycie python -m pip jest praktyczne, ponieważ uruchamia pip powiązany z konkretną instalacją Pythona.

Po instalacji:

Przykładowy schemat:

```python
schema = {
    'type': 'object',
    'required': ['id', 'amount', 'currency'],
    'properties': {
        'id': {'type': 'integer'},
        'amount': {'type': 'number'},
        'currency': {
            'type': 'string',
            'enum': ['PLN', 'EUR', 'USD']
        }
    },
    'additionalProperties': False
}
```

Walidacja:

```python
from jsonschema import validate

transaction = {
    'id': 1,
    'amount': 150.50,
    'currency': 'EUR'
}

validate(instance=transaction, schema=schema)
```

Jeżeli dane są poprawne, funkcja kończy działanie bez zwracania wyniku (`None`).

Jeżeli nie są poprawne, zgłasza `ValidationError`.

**Istotne:** `validate()` sprawdza również poprawność samego schematu przed walidacją danych.

Przy wielokrotnej walidacji z użyciem tego samego schematu można utworzyć validator bezpośrednio, zamiast za każdym razem ponownie sprawdzać schemat. 

**Jest też jeden istotny szczegół:** `format` w JSON Schema nie zawsze oznacza automatyczną walidację formatu.

W bibliotece `jsonschema` trzeba jawnie włączyć `FormatChecker`, a niektóre formaty wymagają dodatkowych zależności.

### 11.2. Inspecting `ValidationError`

Obiekt ValidationError udostępnia informacje. Przykładowe właściwości:

| Property |	Znaczenie |
|-|-|
| `message` |	Komunikat błędu |
| `validator` |	Naruszone ograniczenie, np. type, enum |
| `validator_value` |	Wartość oczekiwana przez ograniczenie |
| `instance` |	Wartość, która nie przeszła walidacji |
| `path` |	Ścieżka do błędnej wartości w danych |
| `schema_path` |	Ścieżka do ograniczenia w schemacie |

### 11.3 Mozliwości biblioteki

JSON Schema pozwala definiować znacznie więcej niż tylko typy i wymagane pola.

| Keyword |	Zastosowanie |
|-|-|
| `minimum` |	Minimalna wartość, włącznie |
| `exclusiveMinimum` |	Minimalna wartość, wyłącznie |
| `maximum` |	Maksymalna wartość, włącznie |
| `exclusiveMaximum` |	Maksymalna wartość, wyłącznie |
| `minLength` |	Minimalna długość stringa |
| `maxLength` |	Maksymalna długość stringa |
| `minItems` |	Minimalna liczba elementów array |
| `maxItems` |	Maksymalna liczba elementów array |
| `enum` |	Dozwolony zbiór wartości |
| `pattern` |	Walidacja stringa przez regex |