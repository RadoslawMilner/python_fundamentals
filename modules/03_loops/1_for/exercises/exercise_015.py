# Module 03.1 — Loops: for

## EXERCISE 15 - Iterate Over a Dictionary
prices = {
    "apple": 3.50,
    "banana": 2.80,
    "orange": 4.20
}
prices_sum = 0
for fruit, price in prices.items():
    print(f"The price of {fruit} is {price}.")
    prices_sum += price

print(f"The sum of all prices is {prices_sum}.")
