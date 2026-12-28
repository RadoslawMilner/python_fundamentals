# Module 04.4 - Functions: Composition & Scope, Closures & First-Class Functions

## EXERCISE 46 - First-Class Functions
def add(a, b):
    a + b

def multiply(a, b):
    a * b

def calculate(operation, a, b):
    return operation(a, b)

calculate(add, 2, 3)
# 5
calculate(multiply, 4, 4)
# 16
