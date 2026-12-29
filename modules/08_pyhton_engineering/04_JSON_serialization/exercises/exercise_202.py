# Module 08.4 — JSON & Serialization

## EXERCISE 202 — validate() vs iter_errors()

from jsonschema import Draft202012Validator

TRANSACTION_SCHEMA = {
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

transaction = {
    'id': 'abc',
    'amount': '150',
    'currency': 'GBP',
    'status': 'pending'
}

def validate_transaction(transaction):
    validator = Draft202012Validator(TRANSACTION_SCHEMA)
    errors = validator.iter_errors(transaction)
    return [error.message for error in errors]

