# Module 04.4 - Functions: Composition & Scope, Closures & First-Class Functions

## EXERCISE 45 - Closure
def create_multiplier(factor):
    print(f"create_multiplier factor: {factor}")

    def multiply(number):
        print(f"multiply number: {number}")
        print(f"return number factor: {number * factor}")
        return number * factor
    
    return multiply

double = create_multiplier(2)
# create_multiplier factor: 2
double
# <function create_multiplier.<locals>.multiply at 0x105389850>
double(10)
# multiply number: 10
# return number factor: 20
# 20
triple = create_multiplier(3)
# create_multiplier factor: 3
triple(10)
# multiply number: 10
# return number factor: 30
# 30
