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