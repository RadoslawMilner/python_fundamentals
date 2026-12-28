# Module 03.1 — Loops: for

## EXERCISE 10 - Find the Largest Number
numbers = [14, 3, 87, 42, 19, 65]
largest_number = numbers[0]
for num in numbers:
    if num > largest_number:
        largest_number = num

print(f"The largest number is: {largest_number}")
