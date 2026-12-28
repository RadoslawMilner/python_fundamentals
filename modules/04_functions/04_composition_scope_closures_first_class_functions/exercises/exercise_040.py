# Module 04.4 - Functions: Composition & Scope, Closures & First-Class Functions

## EXERCISE 40 - Type Hints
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
