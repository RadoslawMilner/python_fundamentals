# Module 02 — Control Flow

## EXERCISE 7 - Truthy or Falsy
value = []
if value:
    print("The value is truthy.")
else:
    print("The value is falsy.")
# for value = [] is falsy, because it is an empty list, which evaluates to False in a boolean context.
# for value = [0] is truthy, because it is a non-empty list, which evaluates to True in a boolean context.
# Despite containing a falsy value (0), the list itself is not empty, so it is considered truthy.
