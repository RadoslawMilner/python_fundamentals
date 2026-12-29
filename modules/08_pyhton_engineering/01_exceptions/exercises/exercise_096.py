# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 96 — Exceptions: fundament
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None

safe_divide(10, 2)
# 5.0
safe_divide(10, 0)
# >>> (None)

