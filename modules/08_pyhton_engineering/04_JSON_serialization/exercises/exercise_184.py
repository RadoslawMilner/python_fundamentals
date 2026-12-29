# Module 08.4 — JSON & Serialization

## EXERCISE 184 — JSONDecodeError vs TypeError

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

