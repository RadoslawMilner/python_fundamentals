# Module 04.4 - Functions: Composition & Scope, Closures & First-Class Functions

## EXERCISE 43 - LEGB Rule (Code Analysis)
x = 'global'
def outer():
    x = 'enclosing'

    def inner():
        print(x)

    inner()

outer()
# przeanalizowałem kod. zgodnie z załozeniami, print powinien być -> enclosing. sprawdziłem:
outer()
# inner() nie ma lokalnego powiazania nazwy x. Dlatego Python przechodzi do enclosing scope i znajduje x = 'enclosing'
