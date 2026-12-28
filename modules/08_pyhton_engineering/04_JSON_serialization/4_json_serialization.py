# Module 08.4 — JSON Serialization

## EXERCISE 171 — JSON Fundamentals - predict:

# 1. Czy poniższy zapis jest poprawnym JSON?
{
    "name": "Alice",
    "age": 30,
    "active": True
}
# Nie, poniewaz Boolean jest zapisany niepoprawnie. Powinno byc: true

# 2. Czy poniższy zapis jest poprawnym Pythonem?
{
    "name": "Alice",
    "age": 30,
    "active": true
}
# Nie, poniewaz Boolean jest zapisany niepoprawnie. Powinno byc: True.
# Obecne true wyglada na niezdefiowana zmienna. Dla mechaniki Pythona nie jest wazne czy jest stosowany podwojny cudzyslow

# 3. Czy JSON może reprezentować następujące obiekty bezpośrednio?
# - Python tuple
# - Python set
# - Python dict
# - Python None

# | Python |	JSON    |	Uwagi                                    |
# |--------|----------|------------------------------------------|
# | tuple  |	Brak    |	Może zostać zserializowany jako array    |   
# | set    |	Brak    |	Wymaga konwersji do obsługiwanego typu   |    
# | dict   |	object  |	Tak, z ograniczeniami dotyczącymi kluczy |    
# | None   |	null    |	Tak, bezpośrednie mapowanie              |   

# 4. Dlaczego JSON jest formatem tekstowym, a nie natywną strukturą danych Pythona?
# JSON jest formatem wymiany danych. Posiada uniwersalny, tekstowy standard.
# Służy do przesyłania danych między systemami.

# 5. Załóżmy, że przesyłasz dane między aplikacją Rails i aplikacją Python. Dlaczego JSON jest użytecznym formatem wymiany danych między tymi systemami?
# odpowiedź pytanie 4

## EXERCISE 172 — Python json module, prediction:

import json

data = {
    'id': 101,
    'amount': 250.50,
    'currency': 'EUR',
    'valid': True,
    'metadata': None
}

serialized = json.dumps(data)
deserialized = json.loads(serialized)

# 1. Jaki będzie output?
print(type(serialized).__name__)
# str
print(type(deserialized).__name__)
# dict
print(type(deserialized['id']).__name__)
# int
print(type(deserialized['amount']).__name__)
# float
print(type(deserialized['valid']).__name__)
# bool
print(type(deserialized['metadata']).__name__)
# NoneType
print(deserialized == data)
# True

# 2. Czy serialized i deserialized są tym samym obiektem?
# serialized — Pythonowy str zawierający JSON;
# deserialized — nowy Pythonowy dict.
# serialized nie jest strukturą danych równoważną deserialized. Jest tekstową reprezentacją danych.

# 3. Czy deserialized jest tym samym obiektem co data?
# '==' sprawdza equality — równość wartości;
# 'is' sprawdza identity — tożsamość obiektu.

print(data == deserialized)  # True
print(data is deserialized)  # False

# json.loads() tworzy nowy obiekt na podstawie tekstowej reprezentacji. Nie odzyskuje pierwotnego obiektu z pamięci.

## EXERCISE 173 — Serialization is not identity preservation, predict:

import json

data = {
    'coordinates': (10, 20),
    'tags': ['python', 'data'],
    'active': True
}

serialized = json.dumps(data)
deserialized = json.loads(serialized)

# 1. Jaki będzie dokładny output?
print(serialized)
# {"coordinates": [10, 20], "tags": ["python", "data"], "active": true}
print(type(deserialized['coordinates']).__name__)
# list
print(type(deserialized['tags']).__name__)
# list
print(deserialized['coordinates'] == data['coordinates'])
# False
print(deserialized['coordinates'] is data['coordinates'])
# False

# 2. Dlaczego coordinates zmieni typ?
# W trakcie konwersji do JSON, zostanie zmienione do array. A z powrotem zostatnie zmienione domyslnie do list. Nie ma tutaj zadnego roziazania aby trzymac w pamieci ostatni typ danych

# 3. Dlaczego porównanie == może dać inny wynik niż oczekiwany, nawet jeśli wartości wyglądają identycznie?
# Równość zależy od implementacji operatora == dla konkretnych typów, a nie od uniwersalnej reguły wymagającej identycznego typu.
# W przypadku list i tuple porównanie zwraca False.
# Natomiast is zwraca False, ponieważ porównujemy dwa odrębne obiekty.

# 4. Co to oznacza dla systemu, który przesyła dane między Pythonem i Rails?
# - Information loss — format nie zachował określonej informacji o oryginalnej reprezentacji.
# - Type conversion — dane otrzymały inny typ po deserializacji.

## EXERCISE 174 - Unsupported Python types, predict:

import json

data = {
    'name': 'Alice',
    'coordinates': (10, 20),
    'tags': {'python', 'data'}
}

serialized = json.dumps(data)

# Tutaj powstanie: TypeError: Object of type set is not JSON serializable
# Problemem jest: set.

# tuple jest obsługiwany przez domyślny serializator. set nie jest.

# 4. Czy json.dumps() częściowo zserializuje słownik, zanim napotka nieobsługiwany typ?
# Serializator przechodzi przez strukturę danych i napotyka kolejne wartości. Nie jest to pojedyncza atomowa operacja bez wewnętrznego przetwarzania.
# Może już przetworzyć część struktury, zanim napotka set. Nie oznacza to jednak, że otrzymasz częściowy wynik.

# - wewnętrzne przetwarzanie części danych;
# - zwrócenie kompletnego wyniku przez json.dumps().
# Drugie nie nastąpi, jeśli wystąpi nieobsłużony TypeError.

## EXERCISE 175 - 'default' parameter, predict:

import json

data = {
    'name': 'Alice',
    'tags': {'python', 'data'}
}

def serialize_custom(value):
    print(type(value))
    if isinstance(value, set):
        return list(value)

    raise TypeError(f'Unsupported type: {type(value).__name__}')

serialized = json.dumps(data, default=serialize_custom)

print(serialized)

# 1. Jaki będzie typ value przekazanego do serialize_custom()?
# set 

# 2. Czy serialize_custom() zostanie wywołana dla name?
# str jest natywnie obsługiwany przez JSON.

# 3. Co się stanie, jeśli funkcja zwróci str(value) zamiast list(value)?
# dla tags zostanie zwrocony string zamiast object

# 4. Dlaczego na końcu funkcji znajduje się raise TypeError?
# Funkcja obsługuje jawnie set oraz odrzuca wszystkie inne nieobsługiwane typy.
# To jest bardziej przewidywalne niż automatyczne konwertowanie nieznanych obiektów na stringi.

# 5. Czy default jest wywoływany dla każdego elementu słownika, czy tylko dla obiektów, których serializator nie obsługuje domyślnie?
# tylko dla obiektów, których serializator nie obsługuje domyślnie.
# Nie jest to callback wykonywany dla każdego elementu struktury.

## EXERCISE 175 - sort_keys and indent, predict:

# json.dumps() pozwala kontrolować format wynikowego JSON.

import json

data = {
    'z': 10,
    'a': 20,
    'm': 30
}

print(json.dumps(data))
print(json.dumps(data, sort_keys=True))
print(json.dumps(data, indent=4))

# 1. Czy sort_keys=True zmieni kolejność kluczy w oryginalnym data?
# Nie. dumps returns new object. it does not mutate
# sortowanie dotyczy reprezentacji JSON, a nie kolejności kluczy w oryginalnym dict.

# 2. Jak będzie wyglądała kolejność kluczy w drugim wyniku?
{"a": 20, "m": 30, "z": 10}

# 3. Co zmienia indent=4?
# daje wciecia. zmienia wizualnosc wydruku. fajne. przy duzych zestawach danych dla czlowieka to duza zmiana.

# 4. Czy dwa JSON stringi mogą reprezentować równoważne dane, mimo że ich tekstowa reprezentacja jest różna?
# tak.


## EXERCISE 176 — json.dump() and json.load(), predcit:

import json

data = {
    'name': 'Alice',
    'age': 30
}

with open('user.json', 'w', encoding='utf-8') as file:
    result = json.dump(data, file, indent=4)

print(result)
# None
print(type(result).__name__)
# NoneType

with open('user.json', 'r', encoding='utf-8') as file:
    loaded_data = json.load(file)

print(loaded_data)
# {
#     'name': 'Alice',
#     'age': 30
# }
print(loaded_data == data)
# True
print(loaded_data is data)
# False

# 2. Co zwraca json.dump()?
# NoneType

# 3. Dlaczego dump() i dumps() mają różne kontrakty zwracanych wartości?
# | Funkcja	      | Zwraca | Działanie |
# | json.dump()   |	None   | Zapisuje do file object |
# | json.dumps()  |	str	   | Zwraca JSON string |

# Różnica wynika z kontraktu API. Jedna funkcja zapisuje wynik, druga zwraca jego tekstową reprezentację.

# 4. Czy json.load() zamyka plik?
# Nie.

# 5. Który element odpowiada za zamknięcie pliku w tym przykładzie?
# context manager, a nie samo open().

# open() tworzy i zwraca obiekt plikowy.

# with zarządza jego lifecycle:
# - wejście do bloku — __enter__();
# - wyjście z bloku — __exit__();
# - zamknięcie pliku.
# json.load() nie zarządza lifecycle przekazanego mu pliku. Korzysta z niego, ale nie zamyka go.

## EXERCISE 177 — JSONDecodeError

import json

invalid_json = '{"name": "Alice", "age": 30'

try:
    data = json.loads(invalid_json)
except json.JSONDecodeError as error:
    print(type(error).__name__)
    print(error.msg)
    print(error.pos)
    print(error.lineno)
    print(error.colno)

# 1. Dlaczego ten JSON jest niepoprawny?
# Brakuje zamykającego }.
# Parser nie może zbudować kompletnego obiektu JSON.

# 2. Jaki wyjątek zostanie zgłoszony?
json.decoder.JSONDecodeError

# 3. Czy JSONDecodeError jest podklasą ValueError?
# tak

## EXERCISE 178 — JSONDecodeError vs TypeError

import json

data = {
    'name': 'Alice',
    'tags': {'python', 'data'}
}

try:
    json.dumps(data)
except json.JSONDecodeError:
    print('Invalid JSON')
except TypeError:
    print('Unsupported Python type')

# 1. Który handler zostanie wykonany?
# except TypeError

# 2. Dlaczego JSONDecodeError nie zostanie przechwycony?
# json.dumps() serializuje obiekt Pythona do JSON stringa. Nie parsuje wejściowego dokumentu JSON.
# Nie ma więc w tym przypadku błędu składni JSON.

## EXERCISE 178 — JSON + pathlib

import json
from pathlib import Path

data = {
    'transactions': [
        {'id': 1, 'amount': 150.50, 'currency': 'EUR'},
        {'id': 2, 'amount': 200.00, 'currency': 'USD'},
        {'id': 3, 'amount': 75.25, 'currency': 'PLN'}
    ],
    'metadata': {
        'total': 3,
        'source': 'financial_api'
    }
}

## EXERCISE 178.1 - Serialization

def save_json(data, destination):
    with open(destination, 'w', encoding='utf-8') as file:
        result = json.dump(data, file, indent=4)

    return result

## EXERCISE 178.2 - Deserialization

def load_json(source):
    with open(source, 'r', encoding='utf-8') as file:
        return json.load(file)

## EXERCISE 178.3 - Verification

destination = Path('data/transactions.json')

result = save_json(data, destination)
loaded_data = load_json(destination)

print(result)               # None
print(type(loaded_data))    # <class 'dict'>
print(loaded_data == data)  # True
print(loaded_data is data)  # False

# Roznica:
# - loaded_data == data jest True poniewaz sa zgodne wartosci
# - loaded_data is data — są to dwa niezależne obiekty w pamięci. Deserializacja utworzyła nową strukturę.

## EXERCISE 179 — JSON formatting - predict:

import json

data = {
    'z': 10,
    'a': 20,
    'name': 'Python'
}

compact = json.dumps(data)
formatted = json.dumps(data, indent=4)
sorted_data = json.dumps(data, indent=4, sort_keys=True)

# 1. Czy compact, formatted i sorted_data reprezentują te same dane?
# tak

# 2. Czy formatted zmienia oryginalny dict data?
# nie

# 3. W jakiej kolejności znajdą się klucze w sorted_data?
# a, name, z

# 4. Czy json.loads(formatted) == data zwróci True?
# tak

## EXERCISE 180 — Unicode encoding - predict:

import json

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

# Czy oba wywołania zwrócą poprawny JSON?
# Różni się reprezentacja tekstowa, nie wartości.

## EXERCISE 181 - Unsupported types and custom serialization

## EXERCISE 180.1 - Prediction

import json
from datetime import datetime

data = {
    'name': 'transaction',
    'created_at': datetime(2026, 12, 15, 14, 30)
}

json.dumps(data)

# 1. Czy serializacja się powiedzie?
# - Serializacja nie powiedzie się. -> Wyjątek: TypeError.
# - datetime jest standardowym typem Pythona, ale nie należy do typów obsługiwanych domyślnie przez JSON encoder. Same: np. set, Path czy własnych instancji klas.

# 2. Jaki wyjątek zostanie zgłoszony?
# hmn, zgaduje ze powinien byc TypeError. Tak samo gdyby byl set.

# 3. Dlaczego datetime sprawia problem, skoro jest standardowym typem Pythona?
# poniewaz nie jest standardowym typem JSONa

## EXERCISE 180.2 — Custom serialization

def serialize_custom(value):
    if isinstance(value, datetime):
        return value.isoformat()

    raise TypeError(f'Unsupported type: {type(value).__name__}')

json.dumps(data, default=serialize_custom)

# predict:
'{ "name": "transaction", "created_at": "2026-12-15T14:30:00" }'

# 1. Co dokładnie otrzymuje serialize_custom() jako argument?
# wartosc: datetime(2026, 12, 15, 14, 30) nalezaca do klucza 'created_at'

# 2. Czy funkcja zostanie wywołana dla name?
# nie, poniewaz wartosc klucza name, jest natywnie obslugiwana przez parser do JSON

# 3. Dlaczego na końcu funkcji znajduje się raise TypeError?
# To zabezpieczenie przed przypadkową serializacją nieznanych typów.
# Bez raise, Encoder potraktuje to None jako JSON null. To mogłoby prowadzić do cichej utraty informacji.
# Dlatego jawne:    raise TypeError(...)     jest dobrym kontraktem.

## EXERCISE 181 - JSON Error Handling - Prediction

import json
from pathlib import Path

# A
json.loads('{"name": "Radek",}')

# B
json.dumps({'tags': {'python', 'ruby'}})

# C
with open('missing.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# D
json.loads('{"age": "thirty"}')

## EXERCISE 181.1 — Identify exceptions

# Dla każdego przypadku określ:
# 1. Czy operacja zakończy się sukcesem?
# A — fail - Trailing comma
# B - fail - set
# C - fail - missing file
# D - success

# 2. Jeśli nie, jaki wyjątek zostanie zgłoszony?
# A - json.decoder.JSONDecodeError
# B - TypeError
# C - FileNotFoundError

# 3. Na jakim etapie występuje problem?
# A - parsing / syntax validation
# B - serialization
# C - wystąpi podczas próby otwarcia pliku, zanim json.load() zostanie wywołane.
#     1. Python wykonuje open().
#     2. System operacyjny próbuje odnaleźć plik.
#     3. Plik nie istnieje.
#     4. open() zgłasza FileNotFoundError.
#     5. Blok with nie zostaje rozpoczęty.

## EXERCISE 181.2 — Distinguish error categories

# Dla przypadku: D:
# 1. Dlaczego parser nie zgłasza błędu?
# poniewaz wszystko jest zgodne. budowa obiektu. syntax.

# 2. Kto powinien sprawdzić, czy age jest liczbą?
# czlowiek, ktory zaimplementuje funkcje, obslugujaca taki przypadek mapowania oraz potencjalny handler

# 3. Dlaczego walidacja danych powinna być oddzielona od parsowania JSON?
# Rozdzielenie oznacza przede wszystkim odpowiedzialność:
# - Parser odpowiada za poprawność składni JSON.
# - Walidator kontraktu odpowiada za strukturę i typy.
# - Logika biznesowa odpowiada za reguły domenowe.
# Nie muszą to być trzy osobne moduły ani trzy osobne funkcje. To rozdzielenie logicznych odpowiedzialności.

## EXERCISE 182 — Practical JSON Processing

# Scenario - transactions.json

import json
from pathlib import Path

def process_transactions(source):
    result = []
    valid_currencies = {'EUR', 'USD', 'PLN'}

    with open(source, 'r', encoding='utf-8') as file:
        data = json.load(file)

    for t in data['transactions']:
        if type(t['id']) is not int:
            continue
        if type(t['amount']) not in (int, float):
            continue
        if t['currency'] not in valid_currencies:
            continue

        result.append(t)

    return result

source = Path('transactions.json')
process_transactions(source)
# [{'id': 1, 'amount': 150.5, 'currency': 'EUR'}, {'id': 2, 'amount': 200.0, 'currency': 'USD'}, {'id': 5, 'amount': 300.0, 'currency': 'PLN'}]

## EXERCISE 183 — JSON Error Handling in Practice
# - missing.json nie istnieje.
# - invalid.json zawiera {"transactions": [}.
# - valid.json zawiera poprawny JSON.

import json
from pathlib import Path

def load_transactions(source):
    try:
        with open(source, 'r', encoding='utf-8') as file:
            data = json.load(file)

    except FileNotFoundError:
        print('File not found')

    except json.JSONDecodeError:
        print('Invalid JSON')

    else:
        print('JSON loaded successfully')
        return data

    finally:
        print('Loading finished')


# A
load_transactions(Path('missing.json'))

# B
load_transactions(Path('invalid.json'))

# C
load_transactions(Path('valid.json'))

## EXERCISE 183.1 — Exception analysis — Prediction

# Dla każdego przypadku określ:
# 1. Który blok zostanie wykonany?
# A: try, except FileNotFoundError, finally
# B: try, except json.JSONDecodeError, finally
# C: try, else, finally

# 2. Jaki będzie output?
# A: File not found
# A: Loading finished

# B: Invalid JSON
# B: Loading finished

# C: JSON loaded successfully
# C: Loading finished

# 3. Czy funkcja zwróci wartość? Jeśli tak, jaką?
# A: Tak. None
# B: Tak. None
# C: Tak. data

# 4. Czy finally wykona się we wszystkich przypadkach?
# Tak

## EXERCISE 183.2 — Exception hierarchy — Prediction

# 1. Dlaczego FileNotFoundError i JSONDecodeError mogą być obsługiwane przez osobne except?
# - FileNotFoundError — problem z dostępem do pliku.
# - JSONDecodeError — problem z parsowaniem zawartości. Oznacza niepoprawną składnię JSON, a niekoniecznie niepoprawną wartość biznesową.

# 2. Czy JSONDecodeError jest podklasą ValueError?
# tak. poniewaz taki wyjatek objawia sie wtedy gdy sam json jest niepoprawnie skonstruowany. np. ma niewlasiciwe nawiasy. wiec cala wartosc tego jsona, jest nieprawidlowa.

# 3. Co się stanie, jeżeli dodamy na początku:
    # except Exception:
        # print('Something went wrong')
    # a dopiero później except FileNotFoundError i except json.JSONDecodeError?

# output: Something went wrong.
# Pierwszy handler przechwyci oba wyjątki, ponieważ oba dziedziczą po Exception.
# Późniejsze handlery nie zostaną osiągnięte.

# !!! IMPORTANT:
# Kolejność handlerów except ma znaczenie.
# Najpierw bardziej szczegółowe wyjątki, później bardziej ogólne.

## EXERCISE 184 — Exception Propagation & Responsibility

# Tym razem skupimy się na decyzji architektonicznej: gdzie powinien być obsługiwany wyjątek?

# Scenario
# Budujemy dwie funkcje:
# - load_json() — odpowiada wyłącznie za odczyt i deserializację JSON.
# - process_transactions() — wykorzystuje odczytane dane i wykonuje dalsze przetwarzanie.

import json
from pathlib import Path

def load_json(source):
    with open(source, 'r', encoding='utf-8') as file:
        return json.load(file)

def process_transactions(source):
    try:
        data = load_json(source)
    except FileNotFoundError:
        print('Source file not found')
        return []
    except json.JSONDecodeError:
        print('Source contains invalid JSON')
        return []

    valid_currencies = {'EUR', 'USD', 'PLN'}
    result = []

    for transaction in data['transactions']:
        if not isinstance(transaction['id'], int):
            continue
        if not isinstance(transaction['amount'], (int, float)):
            continue
        if transaction['currency'] not in valid_currencies:
            continue

        result.append(transaction)

    return result

## EXERCISE 184.1 - Prediction

# Załóżmy trzy sytuacje:
# - A: plik nie istnieje.
# - B: plik zawiera niepoprawny JSON.
# - C: JSON jest poprawny, ale rekord nie zawiera klucza currency.

# Dla każdej sytuacji określ:
# 1. Czy wyjątek zostanie obsłużony?
# - A: Tak, przez handler: except FileNotFoundError
# - B: Tak, przez handler: except json.JSONDecodeError:
# - C: Nie ma obsługi dla wyjątku: KeyError

# 2. Czy zostanie przechwycony przez process_transactions()?
# - A: Tak
# - B: Tak
# - C: Nie

# 3. Co zwróci funkcja lub jaki wyjątek opuści funkcję?
# - A: []
# - B: []
# - C: KeyError

## EXERCISE 184.2 — Architecture

# 1. Dlaczego load_json() nie obsługuje wyjątków samodzielnie?
# funkcja ta ma odczytać i zdeserializować JSON. Nie musi decydować, co aplikacja zrobi z błędem. load_json() nie musi znać szczegółów.

# 2. Dlaczego process_transactions() obsługuje FileNotFoundError i JSONDecodeError?
# Kontrakt tej funkcji zakłada, że brak pliku lub niepoprawny JSON oznacza brak możliwości przetworzenia transakcji, a jej odpowiedzią w takich sytuacjach jest pusta lista.

# 3. Czy Twoim zdaniem KeyError z przypadku C powinien być obsłużony w process_transactions()? Uzasadnij decyzję.
# ponownie. uwazam ze funkcja process_transactions powinna wywolywac funkcje odpowiadajace za walidacje. wsrod tych funkcji walidujacych dane, powinna znalezc sie taka,
# ktora bedzie naturalnie obslugiwac (nie)poprawne waluty

## EXERCISE 185 - Design a validation boundary

# scenario:
transaction = {
    'id': 1,
    'amount': 150.50,
    'currency': 'EUR'
}

# Uwzględnij następujące przypadki:
# 1. Brakuje klucza currency.
# 2. id jest stringiem '1'.
# 3. amount wynosi float('nan').
# 4. currency wynosi 'XYZ'.

# Assign responsibilities

def has_required_fields(transaction):
    # czy transakcja posiada wszystkie wymagane klucze: id, amount, currency
    required_fields = {'id', 'amount', 'currency'}

def has_valid_types(transaction):
    # czy wartosci wymaganych kluczy transakcji sa wlasciwymi typami: 
    # - id is int
    # - amount is int or float
    # - currency is str
    ...

def has_valid_values(transaction):
    # czy wartosci wymaganych kluczy transakcji sa prawidlowe: 
    # - amount jest skończoną liczbą;
    # - amount >= 0.
    # - currency belongs to or is in some defined set/collection
    ...

## EXERCISE 186 - Validate transaction

import math

def validate_transaction(transaction):
    valid_currencies = {'EUR', 'USD', 'PLN'}
    errors = []

    if 'id' not in transaction:
        errors.append('Missing required field: id')
    elif type(transaction['id']) is not int:
        errors.append('Invalid value type for field: id')

    if 'amount' not in transaction:
        errors.append('Missing required field: amount')
    elif type(transaction['amount']) not in (int, float):
        errors.append('Invalid value type for field: amount')
    elif not math.isfinite(transaction['amount']):
        errors.append('Amount must be finite')
    elif transaction['amount'] < 0:
        errors.append('Amount must be non-negative')

    if 'currency' not in transaction:
        errors.append('Missing required field: currency')
    elif not isinstance(transaction['currency'], str):
        errors.append('Invalid value type for field: currency')
    elif transaction['currency'] not in valid_currencies:
        errors.append('Invalid currency')

    return errors

## EXERCISE 187 - Integrating Validation into Processing

from pathlib import Path
import math
import json

def process_transactions(source):
    # load json
    data = load_json(source)

    # process transactions
    # validate root structure

    if type(data) is not dict:
        raise ValueError('Root JSON structure must be dictionary')

    if 'transactions' not in data:
        raise ValueError('Missing required field: transactions')

    if type(data['transactions']) is not list:
        raise ValueError('Transactions must be a list')

    valid_transactions = []
    rejected_transactions = []

    # iterate over transactions
    for index, t in enumerate(data['transactions']):
        if type(t) is not dict:
            rejected_transactions.append(t)
            continue

        # validate transaction
        errors = validate_transaction(t)

        if len(errors == 0):
            valid_transactions.append(t)
        else:
            details = {
                'record_index': index,
                'transaction': t,
                'errors': result['errors']
            }
            rejected_transactions.append(details)

    # aggregate results
    return {
        'valid_transactions': valid_transactions,
        'rejected_transactions': rejected_transactions,
        'summary': {
            'total': len(data['transactions']),
            'accepted': len(valid_transactions),
            'rejected': len(rejected_transactions)
        }
    }

source = Path('transactions.json')
process_transactions(source)
# {'valid_transactions': [{'id': 1, 'amount': 150.5, 'currency': 'EUR'}], 'rejected_transactions': [{'record_index': 1, 'transaction': {'id': 2, 'amount': 'invalid', 'currency': 'USD'}, 'errors': ['Invalid value type for field: amount']}, {'record_index': 2, 'transaction': {'id': 3, 'amount': 200, 'currency': 'XYZ'}, 'errors': ['Invalid currency']}, {'record_index': 3, 'transaction': {'id': 3, 'amount': 200, 'currency': 'XYZ'}, 'errors': ['Invalid currency']}, {'record_index': 4, 'transaction': {'id': 4, 'currency': 'PLN'}, 'errors': ['Missing required field: amount']}], 'summary': {'total': 5, 'accepted': 1, 'rejected': 4}}

## EXERCISE 188 - Cross-record validation: Unique IDs

# 1. Jakiej struktury danych użyjesz do przechowywania wcześniej napotkanych identyfikatorów?
# kolekcji set

# 2. W którym miejscu pętli powinieneś sprawdzać unikalność ID?
# W process_transactions(), ponieważ ta funkcja zarządza iteracją i zna historię przetwarzania.
# w innym przypadku musielibysmy przekazac argument do validate_transaction
# Ale wtedy funkcja zaczyna odpowiadać za dwie różne rzeczy:
# - poprawność pojedynczego rekordu;
# - poprawność rekordu względem historii zbioru.

# 3. Kiedy powinieneś dodać ID do struktury przechowującej identyfikatory?
# nastepnie po dodaniu transakcji do prawidlowych jesli transakcja jest prawidlowa

## EXERCISE 189 - Cross-record validation: Unique IDs (implementation)

from pathlib import Path
import math
import json

def process_transactions(source):
    # load json
    data = load_json(source)

    # process transactions
    # validate root structure

    if type(data) is not dict:
        raise ValueError('Root JSON structure must be dictionary')

    if 'transactions' not in data:
        raise ValueError('Missing required field: transactions')

    if type(data['transactions']) is not list:
        raise ValueError('Transactions must be a list')

    seen_ids = set()
    valid_transactions = []
    rejected_transactions = []

    # iterate over transactions
    for index, t in enumerate(data['transactions']):
        if type(t) is not dict:
            rejected_transactions.append(t)
            continue

        # validate transaction
        errors = validate_transaction(t)
        has_valid_id = ('id' in t and type(t['id']) is int)

        if has_valid_id and t['id'] in seen_ids:
            errors.append('Duplicate transaction ID')

        details = {
            'record_index': index,
            'transaction': t,
            'errors': errors
        }

        if errors:
            rejected_transactions.append(details)
        else:
            valid_transactions.append(t)
            seen_ids.add(t['id'])

        # aggregate results
        return {
            'valid_transactions': valid_transactions,
            'rejected_transactions': rejected_transactions,
            'summary': {
                'total': len(data['transactions']),
                'accepted': len(valid_transactions),
                'rejected': len(rejected_transactions)
            }
        }

source = Path('transactions.json')
process_transactions(source)

## Exercise 190 — JSON serialization: round-trip integrity
# Czy serializacja i deserializacja zachowują semantykę danych?

import json
from datetime import datetime

data = {
    'id': 1,
    'amount': 150.50,
    'tags': ('python', 'finance'),
    'created_at': datetime(2026, 12, 17, 10, 30)
}

# 1. Czy json.dumps(data) zakończy się sukcesem?
# No, because JSON does not have native equivalent for datetime

# 2. Który element sprawia problem?
# datetime, because JSON does not have native equivalent for it

# 3. Czy wcześniejsza wiedza o serializacji tuple pozwala rozwiązać problem datetime?
# no, because tuple can be operated by JSON - it converts it to list (array)

# 4. Czy po zastosowaniu default=str i późniejszym json.loads() odzyskamy pierwotne typy wszystkich wartości?
# nie. zamiast tuple, otrzymamy list. zamiast datetime, otrzymamy str

## Exercise 191 — JSON serialization: round-trip with custom types

import json
from datetime import datetime

data = {
    'id': 1,
    'created_at': datetime(2026, 12, 21, 10, 30)
}

def encode_custom(value):
    if isinstance(value, datetime):
        return {
            '__type__': 'datetime',
            'value': value.isoformat()
        }

    raise TypeError(f'Unsupported type: {type(value).__name__}')


def decode_custom(obj):
    if obj.get('__type__') == 'datetime':
        return datetime.fromisoformat(obj['value'])

    return obj


serialized = json.dumps(data, default=encode_custom)
deserialized = json.loads(serialized, object_hook=decode_custom)

# 1. Jaki typ będzie miało deserialized['created_at']?
# Typ: datetime.datetime — decode_custom() odtwarza obiekt za pomocą datetime.fromisoformat().

# 2. Czy deserialized == data zwróci True?
# True — wartości słownika są równoważne. datetime po round-trip zachowuje tę samą wartość.

# 3. Czy deserialized is data zwróci True?
# False — deserializacja tworzy nowe obiekty.

# 4. Czy encode_custom() zostanie wywołane dla zewnętrznego słownika data?
# wywołany tylko dla created_at, ponieważ zewnętrzny dict jest natywnie obsługiwany przez encoder.

# 5. Czy decode_custom() zostanie wywołane dla zewnętrznego słownika po przetworzeniu zagnieżdżonego obiektu?
# decode_custom(): wywołany dwukrotnie:
# - najpierw dla wewnętrznego słownika reprezentującego datetime,
# - następnie dla zewnętrznego słownika.

# IMPORTANT !!! object_hook działa dla każdego obiektu JSON ({...}), a nie dla każdego elementu JSON. Nie jest wywoływany dla stringów, liczb, tablic, true, false ani null.

## Exercise 192 — JSON Schema validation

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

from jsonschema import validate

transaction = {
    'id': 1,
    'amount': 150.50,
    'currency': 'EUR'
}

validate(instance=transaction, schema=schema)

# Oceń poniższe przypadki. Czy walidacja zakończy się sukcesem, czy ValidationError?
# A: 
{'id': 1, 'amount': 150.50, 'currency': 'EUR'} 
# success

# B:
{'id': '1', 'amount': 150.50, 'currency': 'EUR'}
# ValidationError due to id str

# C:
{'id': 1, 'amount': 150.50}
# ValidationError due to lack of currency

# D:
{'id': 1, 'amount': 150.50, 'currency': 'GBP'}
# ValidationError due to incorrect enum

# E:
{'id': 1, 'amount': 150.50, 'currency': 'EUR', 'status': 'pending'}
# ValidationError due to extra property and additionalProperties: False

# Dodatkowo:
# 1. Czy required sprawdza obecność kluczy, czy również ich typy?
# Sprawdza obecność kluczy. Typy definiuje properties.

# 2. Czy additionalProperties: False oznacza, że wszystkie pola muszą być wymienione w required?
# Odrzuca właściwości, których nie zdefiniowano w properties.
# Ważne: pole może być zdefiniowane w properties, ale nie występować w required. Wtedy jest dozwolone, lecz opcjonalne.

# 3. Czy JSON Schema może zastąpić walidację biznesową?
# JSON Schema nie zastępuje reguł wymagających kontekstu, np. unikalności ID w całym zbiorze transakcji.

## Exercise 193 — First practical use of jsonschema

from jsonschema import validate, ValidationError

transactions = [
    {'id': 1, 'amount': 150.50, 'currency': 'EUR'},
    {'id': '2', 'amount': 200, 'currency': 'PLN'},
    {'id': 3, 'amount': 100, 'currency': 'GBP'},
    {'id': 4, 'amount': 50, 'currency': 'USD', 'status': 'pending'},
    {'id': 5, 'amount': 75}
]

def validate_transaction(transaction):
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

    try:
        validate(instance=transaction, schema=schema)
        return True
    except ValidationError:
        return False

for t in transactions:
    validate_transaction(t)

## Exercise 194 — validate() vs iter_errors()

from jsonschema import Draft202012Validator

TRANSACTION_SCHEMA = {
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

transaction = {
    'id': 'abc',
    'amount': '150',
    'currency': 'GBP',
    'status': 'pending'
}

def validate_transaction(transaction):
    validator = Draft202012Validator(TRANSACTION_SCHEMA)
    errors = validator.iter_errors(transaction)
    return [error.message for error in errors]

## Exercise 195 — Inspecting ValidationError

from jsonschema import Draft202012Validator

TRANSACTION_SCHEMA = {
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

transaction = {
    'id': 'abc',
    'amount': '150',
    'currency': 'GBP',
    'status': 'pending'
}

def inspect_error(transaction):
    validator = Draft202012Validator(TRANSACTION_SCHEMA)
    errors = validator.iter_errors(transaction)
    result = []
    for error in errors:
        error_dict = {
            'message': error.message,
            'validator': error.validator,
            'instance': error.instance,
            'path': list(error.path)
        }
        result.append(error_dict)
    return result

## Exercise 196 — Nested JSON validation and error paths

from jsonschema import Draft202012Validator

TRANSACTION_SCHEMA = {
    'type': 'object',
    'required': ['id', 'customer', 'items'],
    'properties': {
        'id': {'type': 'integer'},
        'customer': {
            'type': 'object',
            'required': ['name', 'email'],
            'properties': {
                'name': {'type': 'string'},
                'email': {'type': 'string'}
            },
            'additionalProperties': False
        },
        'items': {
            'type': 'array',
            'items': {
                'type': 'object',
                'required': ['product', 'quantity'],
                'properties': {
                    'product': {'type': 'string'},
                    'quantity': {'type': 'integer'}
                },
                'additionalProperties': False
            }
        }
    },
    'additionalProperties': False
}

transaction = {
    'id': 1,
    'customer': {
        'name': 'Alice',
        'email': 123
    },
    'items': [
        {'product': 'Keyboard', 'quantity': 1},
        {'product': 'Mouse', 'quantity': '2'}
    ]
}

# ta sama funkcja spelania wciaz kolejne zalozenia. zawdzieczamy to glownie dzieki poprawnie zbudowanej zagniezdzonej TRANSACTION_SCHEMA
def inspect_error(transaction):
    validator = Draft202012Validator(TRANSACTION_SCHEMA)
    errors = validator.iter_errors(transaction)
    result = []
    for error in errors:
        error_dict = {
            'message': error.message,
            'validator': error.validator,
            'instance': error.instance,
            'path': list(error.path)
        }
        result.append(error_dict)
    return result
# dla items, path: ['items', 1, 'quantity']
# wynika to z drzewa:
# - element items, reprezentuje klucz items w dict transaction. 
# - element integer 1, reprezentuje drugi element listy items
# - element quantity, reprezentuje wartosc klucza quntity, ktora jest nieprawidlowa
# dlatego moze zawierac zarowno string jak i integer - po to aby wskazac precyzjnie na miejsce z ktorego wynika blad

## Exercise 197 — JSON Processing Integration

# 197.1. Input - Utwórz plik transactions.json

transactions = {
    "transactions": [
        {"id": 1, "amount": 150.50, "currency": "EUR"},
        {"id": 2, "amount": "200", "currency": "PLN"},
        {"id": 3, "amount": -50, "currency": "USD"},
        {"id": 4, "amount": 75, "currency": "GBP"},
        {"id": 5, "amount": 300, "currency": "PLN", "status": "pending"},
        {"id": 6, "amount": 500, "currency": "EUR"}
    ]
}

import json
from pathlib import Path

source = Path('transactions.json')

with open(source, 'w', encoding='utf-8') as file:
    json.dump(transactions, file, indent=4)

# got file: transactions.json

# 197.2. Schema validation

TRANSACTIONS_SCHEMA = {
    'type': 'object',
    'required': ['transactions'],
    'properties': {
        'transactions': {
            'type': 'array',
            'items': {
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
        }
    },
    'additionalProperties': False
}

from jsonschema import Draft202012Validator

# 197.3 Business validation

def process_transactions(source):
    with source.open('r', encoding='utf-8') as file:
        data = json.load(file)

    validator = Draft202012Validator(TRANSACTIONS_SCHEMA)
    validation_errors = list(validator.iter_errors(data))

    root_errors = []
    record_errors = {}

    for error in validation_errors:
        path = list(error.path)

        if (
            len(path) >= 2
            and path[0] == 'transactions'
            and isinstance(path[1], int)
        ):
            record_index = path[1]

            error_details = {
                'message': error.message,
                'validator': error.validator,
                'instance': error.instance,
                'path': path[2:]
            }

            record_errors.setdefault(record_index, []).append(error_details)

        else:
            root_errors.append(error.message)

    if root_errors:
        raise ValueError(f'Invalid JSON structure: {root_errors}')

    valid_transactions = []
    rejected_transactions = []

    for index, transaction in enumerate(data['transactions']):
        errors = record_errors.get(index, [])

        # Business validation only after successful schema validation.
        if not errors and transaction['amount'] <= 0:
            errors.append({
                'message': 'Amount must be greater than zero',
                'validator': 'business_rule',
                'instance': transaction['amount'],
                'path': ['amount']
            })

        if errors:
            rejected_transactions.append({
                'record_index': index,
                'transaction': transaction,
                'errors': errors
            })
        else:
            valid_transactions.append(transaction)

    return {
        'valid_transactions': valid_transactions,
        'rejected_transactions': rejected_transactions,
        'summary': {
            'total': len(data['transactions']),
            'accepted': len(valid_transactions),
            'rejected': len(rejected_transactions)
        }
    }