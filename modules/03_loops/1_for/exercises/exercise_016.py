# Module 03.1 — Loops: for

## EXERCISE 16 - Nested Loops
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
sum_of_elements = 0
for row in matrix:
    for element in row:
        print("Element:", element)
        sum_of_elements += element

print("Sum of all elements:", sum_of_elements)
