# Module 05.3 — Collections: Sets

## EXERCISE 57 - Common Elements
users_a = {'alex', 'john', 'maria', 'kate'}
users_b = {'john', 'maria', 'peter', 'sarah'}
# first - its an intersection
users_a & users_b
# {'john', 'maria'}
# second - its a difference
users_a - users_b
# {'alex', 'kate'}
