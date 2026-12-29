# Module 08.4 — JSON & Serialization

## EXERCISE 198 — JSON serialization: round-trip integrity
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

