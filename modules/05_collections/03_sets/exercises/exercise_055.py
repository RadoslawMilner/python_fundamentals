# Module 05.3 — Collections: Sets

## EXERCISE 55 - Set Operations
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}
# Union - set sum
a | b
# {1, 2, 3, 4, 5, 6, 7, 8}
# Intersection - all elements from both of sets
a & b
# {4, 5}
# Difference - set difference
a - b
# {1, 2, 3}
b - a
# {8, 6, 7}
# Symetric Difference - elements that appear in only one of the sets
a ^ b
# {1, 2, 3, 6, 7, 8}
# Question: Symetric Difference is the opposite to Intersection?
