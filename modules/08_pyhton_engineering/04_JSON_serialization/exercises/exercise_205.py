# Module 08.4 — JSON & Serialization

## EXERCISE 205 — JSON Processing Integration

# EXERCISE 205.1 - Input - Utwórz plik transactions.json

transactions = {
    "transactions": [
        {"id": 1, "amount": 150.50, "currency": "EUR"},
        {"id": 2, "amount": "200", "currency": "PLN"},
        {"id": 3, "amount": -50, "currency": "USD"},
        {"id": 4, "amount": 75, "currency": "GBP"},
        {"id": 5, "amount": 300, "currency": "PLN", "status": "pending"},
        {"id": 6, "amount": 500, "currency": "EUR"}
    ]
}

import json
from pathlib import Path

source = Path('transactions.json')

with open(source, 'w', encoding='utf-8') as file:
    json.dump(transactions, file, indent=4)

# got file: transactions.json

# EXERCISE 205.2 - Schema validation

TRANSACTIONS_SCHEMA = {
    'type': 'object',
    'required': ['transactions'],
    'properties': {
        'transactions': {
            'type': 'array',
            'items': {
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
        }
    },
    'additionalProperties': False
}

from jsonschema import Draft202012Validator

# EXERCISE 205.3 - Business validation

def process_transactions(source):
    with source.open('r', encoding='utf-8') as file:
        data = json.load(file)

    validator = Draft202012Validator(TRANSACTIONS_SCHEMA)
    validation_errors = list(validator.iter_errors(data))

    root_errors = []
    record_errors = {}

    for error in validation_errors:
        path = list(error.path)

        if (
            len(path) >= 2
            and path[0] == 'transactions'
            and isinstance(path[1], int)
        ):
            record_index = path[1]

            error_details = {
                'message': error.message,
                'validator': error.validator,
                'instance': error.instance,
                'path': path[2:]
            }

            record_errors.setdefault(record_index, []).append(error_details)

        else:
            root_errors.append(error.message)

    if root_errors:
        raise ValueError(f'Invalid JSON structure: {root_errors}')

    valid_transactions = []
    rejected_transactions = []

    for index, transaction in enumerate(data['transactions']):
        errors = record_errors.get(index, [])

        # Business validation only after successful schema validation.
        if not errors and transaction['amount'] <= 0:
            errors.append({
                'message': 'Amount must be greater than zero',
                'validator': 'business_rule',
                'instance': transaction['amount'],
                'path': ['amount']
            })

        if errors:
            rejected_transactions.append({
                'record_index': index,
                'transaction': transaction,
                'errors': errors
            })
        else:
            valid_transactions.append(transaction)

    return {
        'valid_transactions': valid_transactions,
        'rejected_transactions': rejected_transactions,
        'summary': {
            'total': len(data['transactions']),
            'accepted': len(valid_transactions),
            'rejected': len(rejected_transactions)
        }
    }