# Module 04.4 - Functions: Composition & Scope

## EXERCISE 33 - Function Composition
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

## EXERCISE 34 - Early Return
def validate_user(username, password, is_active):
    if not username or not isinstance(username, str) or not username.strip():
        return "Missing username"
    if not password or not isinstance(password, str) or not password.strip():
        return "Missing password"
    if not is_active or not isinstance(is_active, bool):
        return "Account inactive"
    return "Valid user"

validate_user('','','')
# 'Missing username'
validate_user(' ',' ',' ')
# 'Missing username'
validate_user('name',123,' ')
# 'Missing password'
validate_user('name','123',' ')
# 'Account inactive'
validate_user('name','123',123)
# 'Account inactive'
validate_user('name','123',False)
# 'Account inactive'
validate_user('name','123',None)
# 'Account inactive'
validate_user('name','123',True)
# 'Valid user'

## EXERCISE 35 - Type Hints
def calculate_total(price: float,quantity: int) -> float | None:
    return price * quantity

# nie, nie wymusi. tego faktu juz sie nauczylem w exercise 34. besides, w docs jest napisane: 
# "Note The Python runtime does not enforce function and variable type annotations. They can be used by third party tools such as type checkers, IDEs, linters, etc."
# troche... szkoda. szalenie podoba mi sie fakt, ze konwencja pythona wskazuje na pisanie takich elementow - metoda jest DUUUUUZO bardziej readable. A nie trzeba uzywac komentarzy.
# IMO? z Rubiego? Dla mnie to ogromny plus. Natomiast, mialem nadzieje ze jest cos wbudowanego w samego pythona, co by sprzęzało taki dokładny opis z guard against data.
# a jestem ciekaw dlaczego. poniewaz wciez, dwukropka po funkcji - syntax jest guarded bardzo (IMO kolejny plus, eliminuje juz mase potencjalnych silly bugow)

calculate_total(10, 3)
# 30
calculate_total('string', 'niewime3')
# Traceback (most recent call last):
#   File "<python-input-77>", line 1, in <module>
#     calculate_total('string', 'niewime3')
#     ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
#   File "<python-input-73>", line 5, in calculate_total
#     return price * quantity
#            ~~~~~~^~~~~~~~~~
# TypeError: can't multiply sequence by non-int of type 'str'

## EXERCISE 36 - Docstrings
def calculate_average(numbers: list[int | float]) -> float:
    """Calculate average

    Args:
      numbers: List with numbers

    Returns:
      None for invalid data or empty list.
      Float average value for valid data.
    """
    if not numbers or not isinstance(numbers, list):
      return None
    total = 0
    for num in numbers:
      total += num
    return total / len(numbers)

numbers = [1,2,3,3,4,5,6]
calculate_average(numbers)
# 3.4285714285714284

# Module 04.4 - Functions: Scope, Closures & First-Class Functions

## EXERCISE 37 - Nested Functions
def calculate_order(price, quantity):
    def calculate_subtotal():
        return price * quantity

    def calculate_tax(subtotal):
        return subtotal * 1.23

    return calculate_tax(calculate_subtotal())

calculate_order(100, 2)
# 246.0

## EXERCISE 38 - LEGB Rule (Code Analysis)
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

## EXERCISE 39 - Nonlocal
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

## EXERCISE 40 - Closure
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

## EXERCISE 41 - First-Class Functions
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
