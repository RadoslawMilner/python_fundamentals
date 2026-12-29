# Module 08.4 — JSON & Serialization

## EXERCISE 178 — Serialization is not identity preservation, predict:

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

