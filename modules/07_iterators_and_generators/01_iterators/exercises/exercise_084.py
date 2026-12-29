# Module 07.1 — Iterators

## EXERCISE 84 - Iterator state
words = ["Python", "Ruby", "Java", "Go"]

# EXERCISE 84.1
iterator = iter(words)

# EXERCISE 84.2
next(iterator)
# 'Python'

# EXERCISE 84.3
next(iterator)
# 'Ruby'

# EXERCISE 84.4
for num in iterator:
    print(num)

# Java
# Go

# EXERCISE 84.5
for num in iterator:
    print(num)

# EXERCISE 84.6
iterator = iter(words)
for num in iterator:
    print(num)

# Python
# Ruby
# Java
# Go
