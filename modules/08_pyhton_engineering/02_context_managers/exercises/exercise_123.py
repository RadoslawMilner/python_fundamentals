# Module 08.2 — Context Managers

## EXERCISE 123 — Multiple exceptions in ExitStack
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

        if self.name == "inflation_api":
            raise RuntimeError("Failed to disconnect inflation API")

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

# output:
# Connecting to exchange_api
# Connecting to inflation_api
# Connecting to bank_api
# Disconnecting from inflation_api
# Disconnecting from exchange_api
# Traceback (most recent call last):
#   ...
# ConnectionError: Bank API unavailable

# During handling of the above exception, another exception occurred:

# Traceback (most recent call last):
#   ...
# RuntimeError: Failed to disconnect inflation API

# 1. Czy exchange_api.__exit__() zostanie wykonane mimo RuntimeError z inflation_api.__exit__()?
# Tak. ExitStack nie przerywa wykonywania pozostałych callbacków tylko dlatego, że jeden z nich zgłosił wyjątek.

# Kolejność:
# 1. bank_api.__enter__() zgłasza ConnectionError.
# 2. ExitStack rozpoczyna cleanup.
# 3. inflation_api.__exit__() zgłasza RuntimeError.
# 4. ExitStack nadal wykonuje exchange_api.__exit__().
# 5. Po zakończeniu cleanup propaguje końcowy wyjątek.
# Ważne: nie dlatego, że każdy __exit__() musi zawsze zostać wykonany. W tym przypadku dlatego, że ExitStack został zaprojektowany tak, aby wykonać wszystkie zarejestrowane callbacki, nawet jeśli jeden z nich zgłosi wyjątek.

# 2–4. Propagacja i __context__
# Zgadza się:
# - RuntimeError ostatecznie opuszcza ExitStack.
# - ConnectionError nie zostaje utracony.
# - Jest dostępny przez RuntimeError.__context__.
# - Python pokaże oba wyjątki w tracebacku, z informacją, że drugi wystąpił podczas obsługi pierwszego.
# __context__ zachowuje kontekst wyjątku, który był obsługiwany w momencie zgłoszenia nowego wyjątku. To mechanizm diagnostyczny, a nie osobny mechanizm propagacji.

# 5. Czy fetch() zostanie wykonane?
# Nie. Pętla fetch() nie zostanie osiągnięta, ponieważ wyjątek z enter_context() przerywa pierwszą pętlę.

