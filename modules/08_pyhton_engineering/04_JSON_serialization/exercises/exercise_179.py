# Module 08.4 — JSON & Serialization

## EXERCISE 179 - Unsupported Python types, predict:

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

