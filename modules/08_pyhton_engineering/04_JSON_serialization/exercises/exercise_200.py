# Module 08.4 — JSON & Serialization

## EXERCISE 200 — JSON Schema validation

schema = {
    'type': 'object',
    'required': ['id', 'amount', 'currency'],
    'properties': {
        'id': {'type': 'integer'},
        'amount': {'type': 'number'},
        'currency': {
            'type': 'string',
            'enum': ['PLN', 'EUR', 'USD']
        }
    },
    'additionalProperties': False
}

from jsonschema import validate

transaction = {
    'id': 1,
    'amount': 150.50,
    'currency': 'EUR'
}

validate(instance=transaction, schema=schema)

# Oceń poniższe przypadki. Czy walidacja zakończy się sukcesem, czy ValidationError?
# A: 
{'id': 1, 'amount': 150.50, 'currency': 'EUR'} 
# success

# B:
{'id': '1', 'amount': 150.50, 'currency': 'EUR'}
# ValidationError due to id str

# C:
{'id': 1, 'amount': 150.50}
# ValidationError due to lack of currency

# D:
{'id': 1, 'amount': 150.50, 'currency': 'GBP'}
# ValidationError due to incorrect enum

# E:
{'id': 1, 'amount': 150.50, 'currency': 'EUR', 'status': 'pending'}
# ValidationError due to extra property and additionalProperties: False

# Dodatkowo:
# 1. Czy required sprawdza obecność kluczy, czy również ich typy?
# Sprawdza obecność kluczy. Typy definiuje properties.

# 2. Czy additionalProperties: False oznacza, że wszystkie pola muszą być wymienione w required?
# Odrzuca właściwości, których nie zdefiniowano w properties.
# Ważne: pole może być zdefiniowane w properties, ale nie występować w required. Wtedy jest dozwolone, lecz opcjonalne.

# 3. Czy JSON Schema może zastąpić walidację biznesową?
# JSON Schema nie zastępuje reguł wymagających kontekstu, np. unikalności ID w całym zbiorze transakcji.

