# Module 08.2 — Context Managers

## EXERCISE 117 — Exception injection into generator
from contextlib import contextmanager

@contextmanager
def transaction():
    print("BEGIN")

    try:
        yield "transaction_id_123"
        print("COMMIT")

    except ValueError:
        print("ROLLBACK")


with transaction() as tx:
    print(f"Processing {tx}")
    raise ValueError("Invalid transaction")

print("Finished")

# nie uruchomilem kodu

# EXERCISE 117.1 - predict output:
# BEGIN
# Processing transaction_id_123
# ROLLBACK
# Finished

# EXERCISE 117.2 - W którym miejscu generator otrzymuje ValueError?
# Przebieg:
# 1. Generator wykonuje się do yield.
# 2. Zwraca wartość do tx.
# 3. Generator zostaje zawieszony.
# 4. Blok with wykonuje operacje.
# 5. Występuje ValueError.
# 6. contextlib wznawia generator, wstrzykując wyjątek w miejscu yield.
# Technicznie odbywa się to przy użyciu metody generatora throw().

# To bardzo istotna różnica: generator nie tylko jest wznawiany. Jest wznawiany z wyjątkiem.

# EXERCISE 117.3
# Ponieważ wyjątek zostaje przechwycony przez except ValueError.
# Ważne: instrukcja:
print("COMMIT")
# nie zostanie wykonana.
# Wyjątek przerywa normalny przepływ w bloku try i sterowanie przechodzi do except.

# EXERCISE 117.4 - Czy wyjątek zostanie propagowany poza with?
# Nie.
# Po wykonaniu:
# except ValueError:
    # print("ROLLBACK")
# generator kończy działanie normalnie.
# contextlib rozpoznaje, że generator obsłużył wyjątek i zakończył się bez ponownego zgłoszenia go.
# W rezultacie wyjątek zostaje stłumiony.
# Dlatego wykonuje się:
print("Finished")


# EXERCISE 117.5 - Zamiana except ValueError na except TypeError
# TypeError nie przechwyci ValueError.

# W konsekwencji:
# - generator zostaje wznowiony z ValueError;
# - except TypeError nie pasuje;
# - generator przerywa wykonanie;
# - contextlib propaguje wyjątek;
# - Finished nie zostanie wykonane.

# BEGIN
# Processing transaction_id_123
# Traceback (most recent call last):
  # ...
# ValueError: Invalid transaction

