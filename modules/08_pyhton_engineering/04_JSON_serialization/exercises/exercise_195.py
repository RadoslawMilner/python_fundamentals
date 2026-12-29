# Module 08.4 — JSON & Serialization

## EXERCISE 195 - Integrating Validation into Processing

from pathlib import Path
import math
import json

def process_transactions(source):
    # load json
    data = load_json(source)

    # process transactions
    # validate root structure

    if type(data) is not dict:
        raise ValueError('Root JSON structure must be dictionary')

    if 'transactions' not in data:
        raise ValueError('Missing required field: transactions')

    if type(data['transactions']) is not list:
        raise ValueError('Transactions must be a list')

    valid_transactions = []
    rejected_transactions = []

    # iterate over transactions
    for index, t in enumerate(data['transactions']):
        if type(t) is not dict:
            rejected_transactions.append(t)
            continue

        # validate transaction
        errors = validate_transaction(t)

        if len(errors == 0):
            valid_transactions.append(t)
        else:
            details = {
                'record_index': index,
                'transaction': t,
                'errors': result['errors']
            }
            rejected_transactions.append(details)

    # aggregate results
    return {
        'valid_transactions': valid_transactions,
        'rejected_transactions': rejected_transactions,
        'summary': {
            'total': len(data['transactions']),
            'accepted': len(valid_transactions),
            'rejected': len(rejected_transactions)
        }
    }

source = Path('transactions.json')
process_transactions(source)
# {'valid_transactions': [{'id': 1, 'amount': 150.5, 'currency': 'EUR'}], 'rejected_transactions': [{'record_index': 1, 'transaction': {'id': 2, 'amount': 'invalid', 'currency': 'USD'}, 'errors': ['Invalid value type for field: amount']}, {'record_index': 2, 'transaction': {'id': 3, 'amount': 200, 'currency': 'XYZ'}, 'errors': ['Invalid currency']}, {'record_index': 3, 'transaction': {'id': 3, 'amount': 200, 'currency': 'XYZ'}, 'errors': ['Invalid currency']}, {'record_index': 4, 'transaction': {'id': 4, 'currency': 'PLN'}, 'errors': ['Missing required field: amount']}], 'summary': {'total': 5, 'accepted': 1, 'rejected': 4}}

