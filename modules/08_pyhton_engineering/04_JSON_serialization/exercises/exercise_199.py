# Module 08.4 — JSON & Serialization

## EXERCISE 199 — JSON serialization: round-trip with custom types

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

