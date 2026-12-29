# Module 05.3 — Collections: Sets

## EXERCISE 54 - Set Basics
numbers = {1, 2, 3, 3, 4, 4, 5}
numbers
# {1, 2, 3, 4, 5}
numbers.add(6)
numbers
# {1, 2, 3, 4, 5, 6}
numbers.update([7, 8, 9])
numbers
# {1, 2, 3, 4, 5, 6, 7, 8, 9}
numbers.remove(3)
numbers
# {1, 2, 4, 5, 6, 7, 8, 9}
numbers.discard(100)
numbers
# {1, 2, 4, 5, 6, 7, 8, 9}
8 in numbers
# True
