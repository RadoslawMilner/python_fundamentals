# Module 08.2 — Context Managers

## EXERCISE 112 — Failure during cleanup
class Connection:
    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.disconnect()

    def connect(self):
        print("Connecting...")

    def disconnect(self):
        print("Disconnecting...")
        raise RuntimeError("Failed to disconnect")

    def fetch_data(self):
        print("Fetching financial data...")


with Connection() as connection:
    connection.fetch_data()

print("Program continues")

# EXERCISE 112.1 - Przewidź output:
# Connecting...
# Fetching financial data...
# Disconnecting...
# Next Python will display traceback ending with: RuntimeError: Failed to disconnect

# EXERCISE 112.2 - Czy Program continues zostanie wykonane?
# exc_type, exc_value, traceback beda none. poniewaz podczas wykonanywania samej operacji, nie wystepuje exception.
# Python nadal zarządza wykonaniem protokołu context managera. Wywołał __exit__() zgodnie z protokołem. Jednak wyjątek powstały wewnątrz __exit__() przerywa wykonanie tej metody.
# Python nie wywołuje ponownie __exit__() w celu obsłużenia tego nowego wyjątku.

# EXERCISE 112.3 - Który wyjątek zostanie zgłoszony: RuntimeError czy żaden?
# RuntimeError

# EXERCISE 112.4 - Czy pierwotny wyjątek zostanie zachowany? (chodzi o wyjątek występujący wewnątrz bloku with)
# Scenariusz A — wyjątek podczas operacji
# with Connection() as connection:
#     connection.fetch_data()
#     raise ValueError("Invalid data")

# Scenariusz B — wyjątek podczas cleanup
# def disconnect(self):
    # raise RuntimeError("Failed to disconnect")

# Scenariusz C — oba wyjątki jednocześnie
# with Connection() as connection:
    # raise ValueError("Invalid data")

# A podczas wykonywania __exit__() metoda disconnect() zgłasza RuntimeError.
# W scenariuszu C pojawia się ważny mechanizm Pythona: exception chaining, a dokładniej __context__.
# Python zachowuje informację o pierwotnym wyjątku, nawet jeśli podczas obsługi tego wyjątku wystąpi kolejny.
# To nawiązuje bezpośrednio do Exercise 105, w którym poznaliśmy raise ... from ....

