# Module 05.4 — Collections: Dictionaries

## EXERCISE 62 - Dictionary Challenge
transactions = [
    {"user": "Alex", "amount": 100},
    {"user": "Maria", "amount": 250},
    {"user": "Alex", "amount": 50},
    {"user": "John", "amount": 300},
    {"user": "Maria", "amount": 100},
    {"user": "Alex", "amount": 200}
]
def analyze_transactions(transactions):
    new_dict = {}
    for t in transactions:
        user_name = t['user']
        total_amount = t['amount']
        # 2 ways:
        # first:
        if user_name in new_dict:
            new_dict[user_name] += total_amount
        else:
            new_dict[user_name] = total_amount
        
        # second:
        # new_dict[user_name] = new_dict.get(user_name, 0) + total_amount

    return new_dict

analyze_transactions(transactions)
# {'Alex': 350, 'Maria': 350, 'John': 300}
