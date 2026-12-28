# Module 04.4 - Functions: Composition & Scope, Closures & First-Class Functions

## EXERCISE 38 - Function Composition
def calculate_subtotal(price, quantity):
    return price * quantity

calculate_subtotal(100, 3)
# 300

def calculate_discount(subtotal, discount):
    return subtotal * (1 - discount)

calculate_discount(calculate_subtotal(100, 3), 0.1)
# 270.0

def calculate_total(discount_amount, shipping):
    return discount_amount + shipping
    # due to calculated discount_amount the subtotal is more than needed - I removed it

calculate_total(calculate_discount(calculate_subtotal(100, 3), 0.1), 15)
# 285.0

def calculate_order(price, quantity, discount, shipping):
    subtotal = calculate_subtotal(price, quantity)
    discount_amount = calculate_discount(subtotal, discount)
    return calculate_total(discount_amount, shipping)

calculate_order(100, 3, 0.1, 15)
# 285.0
