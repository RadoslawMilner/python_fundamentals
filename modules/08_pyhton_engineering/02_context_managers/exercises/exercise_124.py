# Module 08.2 — Context Managers

## EXERCISE 124 - ExitStack vs nested with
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

# Analiza: Variant A - nested with:
with DataSource("exchange_api") as exchange:
    with DataSource("inflation_api") as inflation:
        with DataSource("bank_api") as bank:
            exchange.fetch()
            inflation.fetch()
            bank.fetch()

# Analiza: Variant B - ExitStack:
from contextlib import ExitStack

sources = ["exchange_api", "inflation_api", "bank_api"]

with ExitStack() as stack:
    connections = []

    for source in sources:
        connection = stack.enter_context(DataSource(source))
        connections.append(connection)

    for connection in connections:
        connection.fetch()

# 1. Czy kolejność Connecting i Disconnecting będzie identyczna w obu wariantach?
# Tak. Poniewaz dla obu wariantow jest zastosowane LIFO.

# 2. Czy kolejność fetch() będzie identyczna?
# Nested with: kolejność wynika bezpośrednio z instrukcji.
# ExitStack: kolejność wynika z iteracji po connections.

# 3. Co stanie się, jeśli bank_api.__enter__() zgłosi ConnectionError? Które zasoby zostaną zamknięte w każdym wariancie?
# W obu wariantach exchange_api i inflation_api zostaną zamknięte.
# Istotny szczegół: bank_api.__exit__() nie zostanie wywołane, ponieważ jego __enter__() nie zakończyło się sukcesem.

# 4. Jaka jest zasadnicza różnica między tymi rozwiązaniami, skoro oba zapewniają cleanup w odwrotnej kolejności?
# ExitStack nie jest po prostu bardziej abstrakcyjnym zamiennikiem with. Rozwiązuje konkretny problem — dynamiczne zarządzanie cyklem życia wielu zasobów.

