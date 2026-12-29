# Module 08.4 — JSON & Serialization

## EXERCISE 203 — Inspecting ValidationError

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

def inspect_error(transaction):
    validator = Draft202012Validator(TRANSACTION_SCHEMA)
    errors = validator.iter_errors(transaction)
    result = []
    for error in errors:
        error_dict = {
            'message': error.message,
            'validator': error.validator,
            'instance': error.instance,
            'path': list(error.path)
        }
        result.append(error_dict)
    return result

