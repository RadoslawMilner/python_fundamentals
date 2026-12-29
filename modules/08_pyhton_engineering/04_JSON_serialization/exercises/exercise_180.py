# Module 08.4 — JSON & Serialization

## EXERCISE 180 - 'default' parameter, predict:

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

