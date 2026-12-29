# Module 08.4 — JSON & Serialization

## EXERCISE 185 — JSON + pathlib

import json
from pathlib import Path

data = {
    'transactions': [
        {'id': 1, 'amount': 150.50, 'currency': 'EUR'},
        {'id': 2, 'amount': 200.00, 'currency': 'USD'},
        {'id': 3, 'amount': 75.25, 'currency': 'PLN'}
    ],
    'metadata': {
        'total': 3,
        'source': 'financial_api'
    }
}

# EXERCISE 185.1 - Serialization

def save_json(data, destination):
    with open(destination, 'w', encoding='utf-8') as file:
        result = json.dump(data, file, indent=4)

    return result

# EXERCISE 185.2 - Deserialization

def load_json(source):
    with open(source, 'r', encoding='utf-8') as file:
        return json.load(file)

# EXERCISE 185.3 - Verification

destination = Path('data/transactions.json')

result = save_json(data, destination)
loaded_data = load_json(destination)

print(result)               # None
print(type(loaded_data))    # <class 'dict'>
print(loaded_data == data)  # True
print(loaded_data is data)  # False

# Roznica:
# - loaded_data == data jest True poniewaz sa zgodne wartosci
# - loaded_data is data — są to dwa niezależne obiekty w pamięci. Deserializacja utworzyła nową strukturę.

