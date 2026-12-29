# Module 08.4 — JSON & Serialization

## EXERCISE 204 — Nested JSON validation and error paths

from jsonschema import Draft202012Validator

TRANSACTION_SCHEMA = {
    'type': 'object',
    'required': ['id', 'customer', 'items'],
    'properties': {
        'id': {'type': 'integer'},
        'customer': {
            'type': 'object',
            'required': ['name', 'email'],
            'properties': {
                'name': {'type': 'string'},
                'email': {'type': 'string'}
            },
            'additionalProperties': False
        },
        'items': {
            'type': 'array',
            'items': {
                'type': 'object',
                'required': ['product', 'quantity'],
                'properties': {
                    'product': {'type': 'string'},
                    'quantity': {'type': 'integer'}
                },
                'additionalProperties': False
            }
        }
    },
    'additionalProperties': False
}

transaction = {
    'id': 1,
    'customer': {
        'name': 'Alice',
        'email': 123
    },
    'items': [
        {'product': 'Keyboard', 'quantity': 1},
        {'product': 'Mouse', 'quantity': '2'}
    ]
}

# ta sama funkcja spelania wciaz kolejne zalozenia. zawdzieczamy to glownie dzieki poprawnie zbudowanej zagniezdzonej TRANSACTION_SCHEMA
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
# dla items, path: ['items', 1, 'quantity']
# wynika to z drzewa:
# - element items, reprezentuje klucz items w dict transaction. 
# - element integer 1, reprezentuje drugi element listy items
# - element quantity, reprezentuje wartosc klucza quntity, ktora jest nieprawidlowa
# dlatego moze zawierac zarowno string jak i integer - po to aby wskazac precyzjnie na miejsce z ktorego wynika blad

