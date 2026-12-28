# Module 04.2 - Functions — Parameters, Arguments & Scope

## EXERCISE 26 - Keyword Arguments
def calculate_order(price, quantity, shipping_cost):
    return price * quantity + shipping_cost

print(calculate_order(shipping_cost=10, price=100, quantity=2))  # Output: 210
