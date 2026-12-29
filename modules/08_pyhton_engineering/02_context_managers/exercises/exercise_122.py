# Module 08.2 — Context Managers

## EXERCISE 122 - Exception during resource acquisition
class DataSource:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"Connecting to {self.name}")

        if self.name == "bank_api":
            raise ConnectionError("Bank API unavailable")

        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"Disconnecting from {self.name}")

    def fetch(self):
        print(f"Fetching from {self.name}")

from contextlib import ExitStack

sources = [
    "exchange_api",
    "inflation_api",
    "bank_api"
]

with ExitStack() as stack:
    connections = []

    for source in sources:
        ds = DataSource(source)
        connection = stack.enter_context(ds)
        connections.append(connection)

    for connection in connections:
        connection.fetch()

# predicted outcome:
# Connecting to exchange_api
# Connecting to inflation_api
# Connecting to bank_api
# ConnectionError: "Bank API unavailable"
# Fetching from exchange_api
# Fetching from bank_api
# Disconnecting from bank_api
# Disconnecting from inflation_api
# Disconnecting from exchange_api
# opusci ConnectionError

# which is wrong

# correct one:
# Connecting to exchange_api
# Connecting to inflation_api
# Connecting to bank_api
# Disconnecting from inflation_api
# Disconnecting from exchange_api
# Traceback (most recent call last): ConnectionError: Bank API unavailable

# Dlaczego bank_api.__exit__() nie zostaje wykonane?

# 2xIMPORTANT !!!!!!!!
# ExitStack.enter_context() rejestruje metodę __exit__() dopiero po pomyślnym zakończeniu __enter__().

# bank_api.__enter__() nie kończy się poprawnie.
# W konsekwencji bank_api.__exit__() nie zostaje zarejestrowane w ExitStack.
# Natomiast dwa poprzednie zasoby zostały poprawnie zarejestrowane.
# To właśnie dlatego zostają zamknięte.

# 2xIMPORTANT !!!!!!!!

# 1. Wyjątek przerywa wykonywanie bloku with.
# 2. Python wywołuje ExitStack.__exit__().
# 3. ExitStack przechodzi przez zarejestrowane callbacki w kolejności LIFO.
# 4. Wywołuje inflation_api.__exit__().
# 5. Wywołuje exchange_api.__exit__().
# 6. Nieobsłużony ConnectionError propaguje dalej.
# To ważne rozróżnienie: cleanup nie wymaga wcześniejszego przechwycenia wyjątku.


# - bank_api.__enter__() zgłasza ConnectionError;
# - inflation_api.__exit__() zgłasza RuntimeError;
# - exchange_api.__exit__() wykonuje się normalnie.
# ExitStack nadal będzie próbował wykonać pozostałe callbacki.

# Jednak wyjątek powstały podczas cleanup może zmienić końcowy wyjątek propagowany przez stos.

# Warto to zapamiętać przy projektowaniu niezawodnych systemów.

