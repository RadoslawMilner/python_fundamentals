# Module 04.4 - Functions: Composition & Scope, Closures & First-Class Functions

## EXERCISE 42 - Nested Functions
def calculate_order(price, quantity):
    def calculate_subtotal():
        return price * quantity

    def calculate_tax(subtotal):
        return subtotal * 1.23

    return calculate_tax(calculate_subtotal())

calculate_order(100, 2)
# 246.0
