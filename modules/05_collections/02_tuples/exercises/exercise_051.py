# Module 05.2 — Collections: Tuples

## EXERCISE 51 - Tuple Basics
person = ("Alex", 30, "Warsaw", "Developer")
person[0]
# 'Alex'
person[-1]
# 'Developer'
person[1:3]
# (30, 'Warsaw')
"Warsaw" in person
# True
person[1] = 60
# Traceback (most recent call last):
#   File "<python-input-286>", line 1, in <module>
#     person[1] = 60
#     ~~~~~~^^^
# TypeError: 'tuple' object does not support item assignment
