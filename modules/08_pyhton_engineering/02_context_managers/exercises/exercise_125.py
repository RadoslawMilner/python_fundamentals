# Module 08.2 — Context Managers

## EXERCISE 125 — Context Managers: final checkpoint
class ManagedConnection:
    def __enter__(self):
        print('Connecting to...')
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if issubclass(exc_type, ConnectionError):
            print('ROLLBACK ')

        else:
            print('COMMIT ')
        
        print('Disconnecting from...')

# Variant A - error-free
with ManagedConnection() as project:
    pass

# Variant B - error
with ManagedConnection() as project:
    raise ConnectionError
