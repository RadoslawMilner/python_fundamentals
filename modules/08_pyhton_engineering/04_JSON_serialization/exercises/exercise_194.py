# Module 08.4 — JSON & Serialization

## EXERCISE 194 - Validate transaction

import math

def validate_transaction(transaction):
    valid_currencies = {'EUR', 'USD', 'PLN'}
    errors = []

    if 'id' not in transaction:
        errors.append('Missing required field: id')
    elif type(transaction['id']) is not int:
        errors.append('Invalid value type for field: id')

    if 'amount' not in transaction:
        errors.append('Missing required field: amount')
    elif type(transaction['amount']) not in (int, float):
        errors.append('Invalid value type for field: amount')
    elif not math.isfinite(transaction['amount']):
        errors.append('Amount must be finite')
    elif transaction['amount'] < 0:
        errors.append('Amount must be non-negative')

    if 'currency' not in transaction:
        errors.append('Missing required field: currency')
    elif not isinstance(transaction['currency'], str):
        errors.append('Invalid value type for field: currency')
    elif transaction['currency'] not in valid_currencies:
        errors.append('Invalid currency')

    return errors

