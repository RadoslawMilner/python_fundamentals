# Module 03.2 — Loops: while

## EXERCISE 21 - Skip and Stop
numbers = [2, 5, 8, 11, 14, 17, 20, 23, 26]
for num in numbers:
    if num > 20:
        break
    if num % 2 == 0:
        print(num)
        continue
