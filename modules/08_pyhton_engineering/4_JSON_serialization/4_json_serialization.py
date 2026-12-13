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

## Exercise 172 — Python json module, prediction:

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

## Exercise 173 — Serialization is not identity preservation, predict:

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

## Exercise 174 - Unsupported Python types, predict:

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

## Exercise 175 - 'default' parameter, predict:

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

## Exercise 175 - sort_keys and indent, predict:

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


## Exercise 176 — json.dump() and json.load(), predcit:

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