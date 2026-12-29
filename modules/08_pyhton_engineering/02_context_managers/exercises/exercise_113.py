# Module 08.2 — Context Managers

## EXERCISE 113 — Two exceptions, one context manager
class Connection:
    def __enter__(self):
        print("Connecting...")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Disconnecting...")
        raise RuntimeError("Failed to disconnect")

    def fetch_data(self):
        print("Fetching data...")


with Connection() as connection:
    connection.fetch_data()
    raise ValueError("Invalid financial data")

print("Program continues")

# nie uruchomilem kodu

# EXERCISE 113.1 - Jaki wyjątek będzie końcowym, propagowanym wyjątkiem?
# W bloku with występuje ValueError.
# Python wywołuje __exit__(), przekazując informacje o ValueError.
# __exit__() rozpoczyna cleanup.
# jest zgłaszany RuntimeError.
# Nowy wyjątek propaguje dalej.
# Końcowym wyjątkiem jest RuntimeError.

# EXERCISE 113.2 - Czy ValueError całkowicie znika, czy Python zachowuje o nim informację?
# Python zachowuje pierwotny wyjątek jako kontekst nowego wyjątku.
runtime_error.__context__  # ValueError instance
# IMPORTANT!!! __context__ przechowuje instancję wyjątku, nie samą klasę.
# Ponadto Python domyślnie wyświetli oba wyjątki w tracebacku, używając komunikatu:
# During handling of the above exception, another exception occurred:

# EXERCISE 113.3 - Rola __context__
# Poprawnie, ale dodajmy istotne rozróżnienie.
# Atrybut	      |   Znaczenie
# __context__	  |   Poprzedni wyjątek podczas obsługi którego wystąpił nowy
# __cause__	    |   Wyjątek jawnie wskazany przez raise ... from ...

runtime_error.__context__  # ValueError
runtime_error.__cause__    # None
# Nie użyliśmy raise ... from ..., więc nie ustawiliśmy jawnej przyczyny.

# EXERCISE 113.4 - Program continues
# Poprawnie.
# RuntimeError nie został obsłużony, więc program nie przechodzi do następnej instrukcji.

