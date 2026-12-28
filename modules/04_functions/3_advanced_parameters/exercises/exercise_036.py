# Module 04.3 - Functions: Advanced Parameters

## EXERCISE 36 - Keyword-only Arguments
def calculate_shipping(weight, *, express=False, insurance=False):
    # weight does not influence anything in assuptions
    base_cost = 15
    total = base_cost
    if express:
        total += 20
    if insurance:
        total += 10
    return total

calculate_shipping(10, express=False, insurance=False)
# 15
calculate_shipping(10, express=True, insurance=False)
# 35
calculate_shipping(10, express=False, insurance=True)
# 25
calculate_shipping(10, express=True, insurance=True)
# 45
