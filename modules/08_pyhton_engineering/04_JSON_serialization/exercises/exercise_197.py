# Module 08.4 — JSON & Serialization

## EXERCISE 197 - Cross-record validation: Unique IDs (implementation)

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

    seen_ids = set()
    valid_transactions = []
    rejected_transactions = []

    # iterate over transactions
    for index, t in enumerate(data['transactions']):
        if type(t) is not dict:
            rejected_transactions.append(t)
            continue

        # validate transaction
        errors = validate_transaction(t)
        has_valid_id = ('id' in t and type(t['id']) is int)

        if has_valid_id and t['id'] in seen_ids:
            errors.append('Duplicate transaction ID')

        details = {
            'record_index': index,
            'transaction': t,
            'errors': errors
        }

        if errors:
            rejected_transactions.append(details)
        else:
            valid_transactions.append(t)
            seen_ids.add(t['id'])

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

