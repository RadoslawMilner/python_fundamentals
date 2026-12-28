# Module 04.4 - Functions: Composition & Scope, Closures & First-Class Functions

## EXERCISE 44 - Nonlocal
def create_counter():
    counter = 0
    def increment():
        counter += 1
        return counter
    
    return increment

create_counter()
# <function create_counter.<locals>.increment at 0x1053894e0>
counter = create_counter()
counter()
# Traceback (most recent call last):
#   File "<python-input-126>", line 1, in <module>
#     counter()
#     ~~~~~~~^^
#   File "<python-input-123>", line 4, in increment
#     counter += 1
#     ^^^^^^^
# UnboundLocalError: cannot access local variable 'counter' where it is not associated with a value
def create_counter():
    counter = 0
    def increment():
        nonlocal counter
        counter += 1
        return counter
    
    return increment

counter()
# Traceback (most recent call last):
#   File "<python-input-128>", line 1, in <module>
#     counter()
#     ~~~~~~~^^
#   File "<python-input-123>", line 4, in increment
#     counter += 1
#     ^^^^^^^
# UnboundLocalError: cannot access local variable 'counter' where it is not associated with a value
counter = create_counter()
counter()
# 1
counter()
# 2
counter()
# 3

# Bardzo sie ciesze ze wykonalem calosc w terminalu. Na poczatku, potwierdzilem sobie w glowie, ze bez nonlocal, ten przypadke sie wywali. To jest jasne.
# Jednakze, odkrylem ze jesli funkcja zostanie zdefiniowana, przypisana do zmiennej.
# Nastepnie zmieniona, to zmiana tej funkcji NIE ma od razu przelo enia na ta zmienna.
# Poniewaz siedzi w memory. Zgodnie z wczesniejszymi wytłumaczeniami działania przypisywania referencji do zmiennych i share-owania obiektów.
# wiec trzeba zdefiniowac na nowo zmienna wraz z updated function.
