# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 105 — raise ... from ...
def load_user_age(value):
    try:
        return int(value)
    except ValueError as error:
        raise InvalidTransactionError('Invalid user age') from error

load_user_age('35')
load_user_age('abc')
# Traceback (most recent call last):
#   File "<python-input-45>", line 3, in load_user_age
#     int(value)
#     ~~~^^^^^^^
# ValueError: invalid literal for int() with base 10: 'abc'

# The above exception was the direct cause of the following exception:

# Traceback (most recent call last):
#   File "<python-input-47>", line 1, in <module>
#     load_user_age('abc')
#     ~~~~~~~~~~~~~^^^^^^^
#   File "<python-input-45>", line 5, in load_user_age
#     raise InvalidTransactionError('Invalid user age') from error
# InvalidTransactionError: Invalid user age

# odpowiedz: 
# Warto zachowac OG watek w celu ulatwienia trackingu/bugfixingu.
# 'raise NewError(...) from error' rozni sie od zwykłego 'raise NewError(...)' zwracanym komunikatem:
# for: 'raise NewError(...) from error': 'The above exception was the direct cause of the following exception:'
# for: 'raise NewError(...)': 'During handling of the above exception, another exception occurred:'

# - raise NewError(...) from error — jawnie określa przyczynę (__cause__).
# - raise NewError(...) wewnątrz except — Python automatycznie zachowuje kontekst (__context__).
# - raise NewError(...) from None — ukrywa prezentację pierwotnego kontekstu w tracebacku.
