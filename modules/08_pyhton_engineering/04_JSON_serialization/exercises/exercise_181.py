# Module 08.4 — JSON & Serialization

## EXERCISE 181 - sort_keys and indent, predict:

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


