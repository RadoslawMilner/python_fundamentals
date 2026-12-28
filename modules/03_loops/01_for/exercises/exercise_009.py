# Module 03.1 — Loops: for

## EXERCISE 9 - Count Even Numbers
numbers = [3, 8, 11, 14, 17, 20, 25, 30]
even_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1

print(f"The number of even numbers is: {even_count}")
