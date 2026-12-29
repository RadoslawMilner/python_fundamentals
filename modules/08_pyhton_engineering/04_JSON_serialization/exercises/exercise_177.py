# Module 08.4 — JSON & Serialization

## EXERCISE 177 — Python json module, prediction:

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

