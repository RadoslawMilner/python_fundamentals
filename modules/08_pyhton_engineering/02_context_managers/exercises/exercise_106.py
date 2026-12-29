# Module 08.2 — Context Managers

## EXERCISE 106 - Understanding the execution order
class Resource:
    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")


resource = Resource()

with resource as item:
    print("Inside context")

# Nie uruchomilem kodu

# EXERCISE 106.1
# Entering context
# Inside context
# Exiting context

# EXERCISE 106.2
# metoda '__enter__()' zwraca wartosc, przypisywana do zmiennej po 'as'. 
# metoda ta znajduje sie w klasie 'Resource'. Zostala utworzona instancja klasy w zmiennej 'resource'
# item to wartosc zwrocona przez 'resource.__enter__()'

# IMPORTANT !!!
# 'as item' nie przypisuje automatycznie obiektu context managera. Przypisuje wynik __enter__().

# EXERCISE 106.3
# tak. poniewaz '__exit__()' otrzymuje informacje o wyjatku jesli tak nastapi. ValueError jest wyjatkiem.
# co wiecej, jest nawet wyposazony aby przyjac taki wyjatek. 
# Na koniec moze zadecydowac, czy taki wyjatek propagowac dalej.

