# Module 04.2 - Functions — Parameters, Arguments & Scope

## EXERCISE 27 - Default Parameters
def calculate_order(price, quantity, shipping_cost=15):
    return price * quantity + shipping_cost

print(calculate_order(10, 2))      # Output: 35
print(calculate_order(10, 2, 20))  # Output: 40
