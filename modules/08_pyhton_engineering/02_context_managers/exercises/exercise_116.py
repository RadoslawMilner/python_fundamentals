# Module 08.2 — Context Managers

## EXERCISE 116 — Generator state and context managers
from contextlib import contextmanager

@contextmanager
def transaction():
    print("BEGIN")

    yield "transaction_id_123"

    print("COMMIT")


with transaction() as tx:
    print(f"Processing {tx}")

print("Finished")

# nie uruchomilem kodu

# EXERCISE 116.1 - Przewidź dokładny output.
# BEGIN
# Processing transaction_id_123"
# COMMIT
# Finished

# EXERCISE 116.2 - W którym momencie generator zostaje zawieszony?
# Po zwroceniu "transaction_id_123" do tx

# EXERCISE 116.3 - Kto wznawia jego wykonanie?
# Zakończenie bloku with powoduje, że context manager wznawia generator.
# Technicznie robi to mechanizm contextlib, który zarządza iteracją generatora.

# EXERCISE 116.4 - Czy COMMIT wykona się, jeżeli wewnątrz with wystąpi ValueError?

# Jeżeli wewnątrz bloku wystąpi nieobsłużony wyjątek, contextlib wznowi generator, przekazując mu ten wyjątek w miejscu yield.
# Czyli nasz generator:
@contextmanager
def transaction():
    print("BEGIN")

    yield "transaction_id_123"

    print("COMMIT")

# zachowuje się tak, jakby wyjątek został zgłoszony bezpośrednio w miejscu yield.

# W konsekwencji:
# - generator zostaje wznowiony;
# - wyjątek zostaje zgłoszony w miejscu yield;
# - instrukcja print("COMMIT") nie zostaje wykonana;
# - wyjątek propaguje dalej.

# EXERCISE 116.5 - Czy ten context manager samodzielnie obsługuje wyjątki?
# Generator otrzymuje wyjątek w miejscu yield, ale sam z siebie go nie obsługuje.
# Może natomiast użyć:
# - try/except — obsługa wyjątku;
# - finally — gwarantowane wykonanie cleanup;
# - raise — ponowna propagacja wyjątku.

