# Module 08.2 — Context Managers

## EXERCISE 118 - uzupełnienie poniższej implementacji:
from contextlib import contextmanager

@contextmanager
def transaction():
    print("BEGIN")

    try:
        yield "transaction_id_123"

    except ValueError:
        print("ROLLBACK")
        raise

    else:
        print("COMMIT")

    finally:
        print("Finished")

with transaction() as tx:
    print(f"Processing {tx}")
    raise ValueError("Invalid transaction")

# output: 
# BEGIN
# Processing transaction_id_123
# ROLLBACK
# Finished
# Traceback (most recent call last):
#   File "<python-input-22>", line 3, in <module>
#     raise ValueError("Invalid transaction")
# ValueError: Invalid transaction

