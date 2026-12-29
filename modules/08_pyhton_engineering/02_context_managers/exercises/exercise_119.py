# Module 08.2 — Context Managers

## EXERCISE 119 — Execution order
# Przeanalizuj:
class Database:
    def __enter__(self):
        print("Opening database")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing database")


class APIConnection:
    def __enter__(self):
        print("Connecting to API")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Disconnecting from API")

class Cache:
    def __enter__(self):
        print("Opening cache")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing cache")

from contextlib import ExitStack

with ExitStack() as stack:
    db = stack.enter_context(Database())
    api = stack.enter_context(APIConnection())

    print("Processing data")

    cache = stack.enter_context(Cache())
    print("Updating cache")

# predicted output:

# Opening database
# Connecting to API
# Processing data
# Opening cache
# Updating cache
# Closing cache
# Disconnecting from API
# Closing database

# odpalilem w terminalu - ten sam result. nice! super.

