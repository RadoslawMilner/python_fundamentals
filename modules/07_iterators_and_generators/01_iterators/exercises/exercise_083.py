# Module 07.1 — Iterators

## EXERCISE 83 - Basic Iterator

# EXERCISE 83.1
numbers = [10, 20, 30, 40, 50]
iterator = iter(numbers)

# EXERCISE 83.2
next(iterator)
# 10
next(iterator)
# 20
next(iterator)
# 30

# EXERCISE 83.3
for num in iterator:
    print(num)
# 40
# 50

# EXERCISE 83.4
next(iterator)
# Traceback (most recent call last):
#   File "<python-input-32>", line 1, in <module>
#     next(iterator)
#     ~~~~^^^^^^^^^^
# StopIteration

# EXERCISE 83.5
iterator = iter(numbers)
while True:
    try:
        num = next(iterator)
    except StopIteration:
        break
    
    print(num)
