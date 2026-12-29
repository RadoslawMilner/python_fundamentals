# Module 08.2 — Context Managers

## EXERCISE 108 — Exception suppression
class Resource:
    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")

        if exc_type is ValueError:
            return True


resource = Resource()

with resource as item:
    print("Inside context")
    raise ValueError("Invalid transaction")

print("After context")

# nie uruchomilem kodu

# EXERCISE 108.1
# tak, poniewaz tym razem, blad przerywajacy program, zostaje stlumiony, za pomoca boolean true, zwroconego przez __exit__

# EXERCISE 108.2
# nie, poniewaz tym razem funkcja __exit__ po prostu zwraca boolean true.

# EXERCISE 108.3
# poniewaz exc_value zwroci nam 'Invalid transaction'

# EXERCISE 108.4
# wyjatek nie zostanie stlumiony, poniewaz warunek bedzie false, wiec nie zwroci true na koncu. zatem exit bedzie propagowal wyjatek.
# zatem program zostanie zatrzymany.

# nie uruchomilem kodu

# pytanie dot. dziedziczenia wyjatkow.
# warunek nie powinien byc prawdziwy. owszem InvalidTransactionError dziedziczy po FinancialError, 
# # lecz wciaz jest inna klasa, mogaca zawierac kolejne dzieci/metody. Ba funkcje nadpisujace znajdujace sie w parent.
# 
