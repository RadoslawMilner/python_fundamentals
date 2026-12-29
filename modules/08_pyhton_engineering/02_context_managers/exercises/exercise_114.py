# Module 08.2 — Context Managers

## EXERCISE 114 — Context Manager vs Exception Chaining
# wariant A:
def __exit__(self, exc_type, exc_value, traceback):
    raise RuntimeError("Cleanup failed")

# wariant B:
def __exit__(self, exc_type, exc_value, traceback):
    raise RuntimeError("Cleanup failed") from exc_value

# EXERCISE 114.1 - Czy w obu wariantach końcowym wyjątkiem będzie RuntimeError?
# tak.

# EXERCISE 114.2 - Jaka jest różnica pomiędzy __context__ i __cause__ w tych wariantach?
# Wyjątek z jawnym łańcuchem w polu __cause__ jest zawsze wyświetlany, jeśli występuje. w tym przypadku 'raise ... from...'
# Wyjątek z niejawnym łańcuchem w polu __context__  (raise...) jest wyświetlany tylko wtedy, gdy __cause__ ma wartość None, a __suppress_context__ ma wartość false.

# Właściwość           |	Wariant A   | 	Wariant B
# __context__          |	ValueError  | 	ValueError
# __cause__	           |  None	      |   ValueError
# __suppress_context__ |	False	      |   True
# Jawne powiązanie	   |  Nie	        |   Tak

# IMPORTANT !!! w wariancie B __context__ nadal przechowuje pierwotny wyjątek.
# raise ... from ... nie usuwa go. Ustawia natomiast jawny __cause__ i __suppress_context__ = True.

# EXERCISE 114.3 - Czy raise ... from ... zmienia kolejność propagowania wyjątków, czy przede wszystkim sposób opisywania ich relacji?
# raise ... from ... zmienia sposób określenia relacji pomiędzy wyjątkami, a nie podstawowy mechanizm propagacji.

