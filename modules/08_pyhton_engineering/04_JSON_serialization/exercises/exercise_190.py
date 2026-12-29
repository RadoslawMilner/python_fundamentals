# Module 08.4 — JSON & Serialization

## EXERCISE 190 — Practical JSON Processing

# Scenario - transactions.json

import json
from pathlib import Path

def process_transactions(source):
    result = []
    valid_currencies = {'EUR', 'USD', 'PLN'}

    with open(source, 'r', encoding='utf-8') as file:
        data = json.load(file)

    for t in data['transactions']:
        if type(t['id']) is not int:
            continue
        if type(t['amount']) not in (int, float):
            continue
        if t['currency'] not in valid_currencies:
            continue

        result.append(t)

    return result

source = Path('transactions.json')
process_transactions(source)
# [{'id': 1, 'amount': 150.5, 'currency': 'EUR'}, {'id': 2, 'amount': 200.0, 'currency': 'USD'}, {'id': 5, 'amount': 300.0, 'currency': 'PLN'}]

