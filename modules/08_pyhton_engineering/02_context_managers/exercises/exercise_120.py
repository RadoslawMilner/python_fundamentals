# Module 08.2 — Context Managers

## EXERCISE 120 — Dynamic resource management
class DataSource:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"Connecting to {self.name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"Disconnecting from {self.name}")

    def fetch(self):
        print(f"Fetching from {self.name}")

from contextlib import ExitStack

sources = ["exchange_api", "inflation_api", "bank_api"]
connections = []

with ExitStack() as stack:
    # ExitStack rejestruje metodę __exit__() danego obiektu.
    for source in sources:
        ds = DataSource(source)
        connection = stack.enter_context(ds) # wywołuje ds.__enter__().
        # Zwrócona wartość trafia do connection.
        connections.append(connection)
        # connections przechowuje uzyskane instancje.

    for connection in connections:
        connection.fetch()
# Po zakończeniu bloku with ExitStack wywołuje zarejestrowane metody __exit__() w kolejności LIFO.

# output:
# Connecting to exchange_api
# Connecting to inflation_api
# Connecting to bank_api
# Fetching from exchange_api
# Fetching from inflation_api
# Fetching from bank_api
# Disconnecting from bank_api
# Disconnecting from inflation_api
# Disconnecting from exchange_api

