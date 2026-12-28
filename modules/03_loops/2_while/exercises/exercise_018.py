# Module 03.2 — Loops: while

## EXERCISE 18 - Sum Until Zero
numbers = [5, 10, 15, 0, 20, 25]
sum_until_zero = 0
index = 0
while index < len(numbers) and numbers[index] != 0:
    num = numbers[index]
    if num == 0:
        break
    sum_until_zero += num
    index += 1

print("sum_until_zero:", sum_until_zero)
