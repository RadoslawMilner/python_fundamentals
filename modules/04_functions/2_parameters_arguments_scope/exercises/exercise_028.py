# Module 04.2 - Functions — Parameters, Arguments & Scope

## EXERCISE 28 - Local Scope (Code Analysis)
x = 100
def calculate():
    x = 50
    return x

result = calculate()
print(result) # Output: 50
print(x) # Output: 100
# x jest w bloku tej funkcji. x w funkcji jest local scope. utworzonym w tej funkcji. dostepnym dla tej funkcji. nie poza nia.
