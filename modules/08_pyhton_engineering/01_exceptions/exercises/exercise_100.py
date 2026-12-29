# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 100 — Exception propagation
def calculate_discount(price, discount):
    if price <= 0:
        raise ValueError('Price must be positive')
    if not 0 <= discount <= 1:
        raise ValueError('Invalid discount')
    
    return price * (1 - discount)

def process_order(price, discount):
    return calculate_discount(price, discount) + 15

process_order(100, 0.2)
# 95.0
process_order(-100, 0.2)
# Traceback (most recent call last):
#   File "<python-input-145>", line 1, in <module>
#     process_order(-100, 0.2)
#     ~~~~~~~~~~~~~^^^^^^^^^^^
#   File "<python-input-143>", line 2, in process_order
#     return calculate_discount(price, discount) + 15
#            ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
#   File "<python-input-142>", line 3, in calculate_discount
#     raise ValueError('Price must be positive')
# ValueError: Price must be positive

# raise Wyjątek dociera do nadrzenej funkcji: Because we call process order function. this function call other one. it is a part of process order function. whole together create 1 whole execution. raise stops execution of calculate discount. which, in turn stops execution process order.

