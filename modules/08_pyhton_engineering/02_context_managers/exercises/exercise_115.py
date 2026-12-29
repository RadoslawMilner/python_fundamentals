# Module 08.2 — Context Managers

## EXERCISE 115 — Understanding @contextmanager
from contextlib import contextmanager

@contextmanager
def connection():
    print("Connecting...")

    yield "Database connection"

    print("Disconnecting...")


with connection() as conn:
    print(conn)

# nie uruchomilem kodu

# EXERCISE 115.1 - predicted output
# Connecting...
# Database connection
# Disconnecting...

# EXERCISE 115.2 - what will be assign to 'conn'?
# yield "Database connection" -> przekazuje tę wartość do zmiennej conn.
# Czyli:
# conn = "Database connection"

# EXERCISE 115.3 - yield vs return
# Zwykły generator:
def numbers():
    yield 1
    yield 2
    yield 3

# Po pierwszym yield generator nie kończy działania.
# Zostaje zawieszony w aktualnym miejscu. Zachowuje swój stan lokalny i może wznowić wykonanie przez next().
# W @contextmanager wykorzystujemy dokładnie tę właściwość.

# Porównaj:
# return
def example():
    print("Before")
    return 10
    print("After")  # unreachable

# Funkcja kończy wykonanie.

# yield
def example():
    print("Before")
    yield 10
    print("After")

# Funkcja zawiesza wykonanie i może zostać wznowiona.

# EXERCISE 115.4 - Co dzieje się po zakończeniu with?
# Tutaj dochodzimy do najważniejszego mechanizmu.

# Sekwencja:
# 1. Python rozpoczyna wykonywanie generatora.
# 2. Generator wykonuje print("Connecting...").
# 3. Generator dociera do yield.
# 4. Zwraca "Database connection" do zmiennej conn.
# 5. Wykonywany jest blok with.
# 6. Po opuszczeniu bloku Python wznawia generator.
# 7. Generator wykonuje print("Disconnecting...").
# 8. Generator kończy działanie.
# To właśnie stanowi podstawę @contextmanager.

