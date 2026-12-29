# Module 08.4 — JSON & Serialization

## EXERCISE 193 - Design a validation boundary

# scenario:
transaction = {
    'id': 1,
    'amount': 150.50,
    'currency': 'EUR'
}

# Uwzględnij następujące przypadki:
# 1. Brakuje klucza currency.
# 2. id jest stringiem '1'.
# 3. amount wynosi float('nan').
# 4. currency wynosi 'XYZ'.

# Assign responsibilities

def has_required_fields(transaction):
    # czy transakcja posiada wszystkie wymagane klucze: id, amount, currency
    required_fields = {'id', 'amount', 'currency'}

def has_valid_types(transaction):
    # czy wartosci wymaganych kluczy transakcji sa wlasciwymi typami: 
    # - id is int
    # - amount is int or float
    # - currency is str
    ...

def has_valid_values(transaction):
    # czy wartosci wymaganych kluczy transakcji sa prawidlowe: 
    # - amount jest skończoną liczbą;
    # - amount >= 0.
    # - currency belongs to or is in some defined set/collection
    ...

