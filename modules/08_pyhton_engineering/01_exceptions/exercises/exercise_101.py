# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 101 — Custom Exceptions
class InsufficientFundsError(Exception):
    pass

def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError('Amount cannot be zero or negative')
    elif amount > balance:
        raise InsufficientFundsError("Insufficient funds")
    else:
        return balance - amount

withdraw(1000, 300)
# 700
withdraw(1000, 1300)
# Traceback (most recent call last):
#   File "<python-input-6>", line 1, in <module>
#     withdraw(1000, 1300)
#     ~~~~~~~~^^^^^^^^^^^^
#   File "<python-input-4>", line 3, in withdraw
#     raise InsufficientFundsError("Insufficient funds")
# InsufficientFundsError: Insufficient funds
withdraw(1000, -50)
# Traceback (most recent call last):
#   File "<python-input-7>", line 1, in <module>
#     withdraw(1000, -50)
#     ~~~~~~~~^^^^^^^^^^^
#   File "<python-input-4>", line 5, in withdraw
#     raise ValueError('Amount cannot be zero or negative')
# ValueError: Amount cannot be zero or negative

# answer to Your question: because ValueError is incorrect for the such condition: 'if amount > balance:'
# just like TypeError != ValueError. Their purposes differs. And in this case. Value is no the problem for such condition. 
# So it's error should not be used in this way. this condition ensure about proper use that function. not value per se.

