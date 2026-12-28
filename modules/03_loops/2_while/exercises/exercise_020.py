# Module 03.2 — Loops: while

## EXERCISE 20 - Search with for else
numbers = [4, 8, 15, 16, 23, 42]
target = 16
for num in numbers:
    if num == target:
        print("Found")
        break
else:
    print("Not found")
