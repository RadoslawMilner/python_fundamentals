# Module 03.1 — Loops: for

## EXERCISE 11 - Search with break
numbers = [5, 12, 18, 23, 31, 42]
target = 23
found = False
for num in numbers:
    if num == target:
        found = True
        break

if found:
    print(f"Number {target} found in the list.")
else:
    print(f"Number {target} not found in the list.")
