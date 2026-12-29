# Module 07.2 — Generators

## EXERCISE 95 — Integracja: generator pipeline
transactions = [
    {"id": 1, "amount": 120.50, "status": "completed"},
    {"id": 2, "amount": 80.00, "status": "pending"},
    {"id": 3, "amount": 250.00, "status": "completed"},
    {"id": 4, "amount": 45.00, "status": "failed"},
    {"id": 5, "amount": 310.00, "status": "completed"},
    {"id": 6, "amount": 175.00, "status": "completed"},
    {"id": 7, "amount": 60.00, "status": "pending"},
]

# tak, sorry. literówki. poprawione.
def completed(transactions):
    for t in transactions:
        if t['status'] == 'completed':
            yield t

def above_100(transactions):
    for t in transactions:
        if t['amount'] >= 100:
            yield t

def taxed(transactions):
    for t in transactions:
        yield dict(id = t['id'], amount = t['amount'], amount_with_tax = t['amount'] * 1.23)

filtered_ts = taxed(above_100(completed(transactions)))
qualifying_transactions_count = 0
amount_sum_before_tax = 0
amount_sum_after_tax = 0
largest_amount_after_tax = 0
for num in filtered_ts:
    qualifying_transactions_count +=1
    amount_sum_before_tax += num['amount']
    amount_sum_after_tax += num['amount_with_tax']
    if num["amount_with_tax"] > largest_amount_after_tax:
        largest_amount_after_tax = num['amount_with_tax']

qualifying_transactions_count
# 4
amount_sum_before_tax
# 855.5
amount_sum_after_tax
# 1052.265
largest_amount_after_tax
# 381.3
