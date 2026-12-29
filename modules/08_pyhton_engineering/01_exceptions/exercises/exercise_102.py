# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 102 — Hierarchia własnych wyjątków
# EXERCISE 102.1
class FinancialError(Exception):
    pass

# EXERCISE 102.2
class InsufficientFundsError(FinancialError):
    pass

class InvalidTransactionError(FinancialError):
    pass

# EXERCISE 102.3
# raise InsufficientFundsError('Insufficient Funds')
# Traceback (most recent call last):
#   File "<python-input-11>", line 1, in <module>
#     raise InsufficientFundsError('Insufficient Funds')
# InsufficientFundsError: Insufficient Funds

# raise InvalidTransactionError('Invalid Transaction')
# Traceback (most recent call last):
#   File "<python-input-12>", line 1, in <module>
#     raise InvalidTransactionError('Invalid Transaction')
# InvalidTransactionError: Invalid Transaction

# EXERCISE 102.4
try:
    raise InsufficientFundsError()
    # or can be use: raise InvalidTransactionError with same output
except FinancialError:
     print('financial error')
# financial error

# EXERCISE 102.5
try:
    raise InsufficientFundsError()
except InsufficientFundsError:
     print('insufficient funds')
# insufficient funds

