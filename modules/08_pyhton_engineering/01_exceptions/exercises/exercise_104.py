# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 104 —  Kolejność except i hierarchia dziedziczenia - utrwalenie
class FinancialError(Exception):
    pass

class InsufficientFundsError(FinancialError):
    pass

class InvalidTransactionError(FinancialError):
    pass

def process_transaction(transaction_type):
    if transaction_type == "withdrawal":
        raise InsufficientFundsError("Insufficient funds")

    if transaction_type == "transfer":
        raise InvalidTransactionError("Invalid transaction")

    if transaction_type == "unknown":
        raise ValueError("Unknown transaction type")

def catch(transaction_type):
    try:
        process_transaction(transaction_type)
    except ValueError: # because at first we should check input value at all
        print('Unknown transaction type')
    except InvalidTransactionError: # because next we should check input of transaction type if its proper
        print('Invalid transaction')
    except InsufficientFundsError: # successively check amount of funds available
        print('Insufficient funds')
    except FinancialError: # at last check general financial error(s)
        print('Financial error')

transaction_type = 'withdrawal'
catch(transaction_type)
# Insufficient funds

transaction_type = 'transfer'
catch(transaction_type)
# Invalid transaction

transaction_type = 'unknown'
catch(transaction_type)
# Unknown transaction type

# Value error nie moze dziedziczyc po FinancialError. Value error jest python's built in exception. Ponadto nie powinien. 
# Value error ma obsługiwac przypadki gdy jest podana wartosc do metody ktora tam zupelnie nie pasuje.

