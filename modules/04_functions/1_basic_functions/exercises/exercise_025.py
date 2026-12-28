# Module 04.1 — Functions

## EXERCISE 25 - Reuse Previous Logic
def find_largest(numbers):
    largest_number = numbers[0]
    for num in numbers:
        if num > largest_number: largest_number = num
    return largest_number
