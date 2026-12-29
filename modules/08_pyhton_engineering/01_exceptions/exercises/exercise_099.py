# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 99 — raise: samodzielne zgłaszanie wyjątków
def calculate_discount(price, discount):
    if price <= 0:
        raise ValueError("Price cannot be negative")
    if not 0 <= discount <= 1:
        raise ValueError("The discount must be between 0 and 1, inclusive")
    return price - price * discount

calculate_discount(100, 0.2)
# 80.0
calculate_discount(-100, 0.2)
# Traceback (most recent call last):
#   File "<python-input-134>", line 1, in <module>
#     calculate_discount(-100, 0.2)
#     ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^
#   File "<python-input-132>", line 3, in calculate_discount
#     raise ValueError("Price cannot be negative")
# ValueError: Price cannot be negative
calculate_discount(100, 1.5)
# Traceback (most recent call last):
#   File "<python-input-135>", line 1, in <module>
#     calculate_discount(100, 1.5)
#     ~~~~~~~~~~~~~~~~~~^^^^^^^^^^
#   File "<python-input-132>", line 5, in calculate_discount
#     raise ValueError("The discount must be between 0 and 1, inclusive")
# ValueError: The discount must be between 0 and 1, inclusive
calculate_discount(100, 0)
# 100

# return - funkcja działa do momentu return, aby zwrocic to co ma na celu zwrocic ta funkcja. return konczy funkcje.
# raise - słuzy do zwrocenia wyjatku. zatrzymuje wykonanie funkcji
# None to stala ktora mowi o braku wartosci.
# ValueError jest wyjatkiem. dzieje sie wtedy gdy funkcja lub operacja otrzymuje zla wartosc.

