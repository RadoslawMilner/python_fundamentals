# Module 08.2 — Context Managers

## EXERCISE 107 — Exception lifecycle

class Resource:
    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")
        print(exc_type)
        print(exc_value)
        print(traceback)

resource = Resource()

with resource as item:
    print("Inside context")
    raise ValueError("Invalid transaction")

print("After context")

# Nie uruchomilem kodu

# EXERCISE 107.1
# Entering context
# Inside context
# Exiting context
# <class 'ValueError'>
# Invalid transaction
# <traceback object>

# EXERCISE 107.2
# Czy After context zostanie wykonane?
# Nie.
# Nie chodzi wyłącznie o to, że instrukcja znajduje się poza with.

# Chodzi o to, że:
# 1. Wewnątrz with występuje ValueError.
# 2. Python wywołuje __exit__().
# 3. __exit__() zwraca domyślnie None.
# 4. Wyjątek nie zostaje stłumiony.
# 5. Python propaguje wyjątek dalej.
# 6. Normalny przepływ programu zostaje przerwany.

# EXERCISE 107.3
# exc_type - <class 'ValueError'> - Klasa wyjątku
# exc_value - Invalid transaction - Instancja wyjątku
# traceback - obiekt przechowujący informacje o stosie wywołań w momencie wystąpienia wyjątku. - Obiekt stosu wywołań

# EXERCISE 107.4
# Python przekazuje informację o wyjątku do __exit__(), dając mu możliwość jego obsłużenia lub stłumienia.

