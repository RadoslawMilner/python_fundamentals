# Module 08.2 — Context Managers

## EXERCISE 109
class FinancialError(Exception):
    pass

class InsufficientFundsError(FinancialError):
    pass

class InvalidTransactionError(FinancialError):
    pass

class InvalidCurrencyError(InvalidTransactionError):
    pass

def __exit__(self, exc_type, exc_value, traceback):
    print("Exiting context")

    if issubclass(exc_type, FinancialError):
        return True

