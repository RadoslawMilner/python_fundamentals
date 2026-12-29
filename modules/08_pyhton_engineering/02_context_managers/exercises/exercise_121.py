# Module 08.2 — Context Managers

## EXERCISE 121 - Conditional resource acquisition
sources = {
    "exchange_api": True,
    "inflation_api": False,
    "bank_api": True
}
with ExitStack() as stack:
    connections = []

    for key, value in sources.items():
        if value:
            ds = DataSource(key)
            connection = stack.enter_context(ds)
            connections.append(connection)

    for connection in connections:
        connection.fetch()

# Connecting to exchange_api
# Connecting to bank_api
# Fetching from exchange_api
# Fetching from bank_api
# Disconnecting from bank_api
# Disconnecting from exchange_api

# ExitStack jest nie tyle wygodniejszy w tym przypadku co wrecz dowozi to, do czego/dlaczego zostal stworzony:
# - dynamiczna liczba zasobów. przeciez mozna modyfikowac liste/dictionary
# - zasoby są dodawane warunkowo - dokładnie.
# - zarządzamy wieloma zasobami w jednym miejscu. ponownie, nic dodac.

