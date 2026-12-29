# Module 08.4 — JSON & Serialization

## EXERCISE 183 — JSONDecodeError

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

