# Module 05.1 — Collections: Lists

## EXERCISE 49 - List Mutation vs Copy
original = [1, 2, 3]
reference = original
shallow_copy = reference.copy()
original
# [1, 2, 3]
reference
# [1, 2, 3]
shallow_copy
# [1, 2, 3]
reference.append(4)
reference
# [1, 2, 3, 4]
original
# [1, 2, 3, 4]
shallow_copy
# [1, 2, 3]
shallow_copy.append(5)
shallow_copy
# [1, 2, 3, 5]
reference
# [1, 2, 3, 4]
original
# [1, 2, 3, 4]

# original and reference are shared object. the variable reference points at the same object as the variable original. thats the aliasing.
# reference is NOT the new object
# shallow_copy is an independent, new object.
# appending 4 to reference variable, mutates lists object. thats why we see changes in reference and original. because these 2 variables share 1 object.
# appending 5 to shallow_copy variable, mutates next object.
