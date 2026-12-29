# Module 08.4 — JSON & Serialization

## EXERCISE 201 — First practical use of jsonschema

from jsonschema import validate, ValidationError

transactions = [
    {'id': 1, 'amount': 150.50, 'currency': 'EUR'},
    {'id': '2', 'amount': 200, 'currency': 'PLN'},
    {'id': 3, 'amount': 100, 'currency': 'GBP'},
    {'id': 4, 'amount': 50, 'currency': 'USD', 'status': 'pending'},
    {'id': 5, 'amount': 75}
]

def validate_transaction(transaction):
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

    try:
        validate(instance=transaction, schema=schema)
        return True
    except ValidationError:
        return False

for t in transactions:
    validate_transaction(t)

