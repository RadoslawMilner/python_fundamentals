# Module 04.2 - Functions — Parameters, Arguments & Scope

## EXERCISE 32 - Return vs Mutation
numbers = [1, 2, 3]
def add_number_mutate(numbers, number):
    numbers.append(number)

def add_number_copy(numbers, number):
    numbers = [10, 20, 30]
    numbers.append(number)
    return numbers

add_number_mutate(numbers, 4)
# >>> numbers
[1, 2, 3, 4]
# >>> add_number_copy(numbers, 20)
[10, 20, 30, 20]

# mam jednak pytanie dotyczace takiej budowy
def add_number_copy(numbers, number):
    numbers_copy = numbers
    numbers_copy.append(number)
    return numbers_copy

add_number_copy(numbers, 10)
# [1, 2, 3, 4, 10]
