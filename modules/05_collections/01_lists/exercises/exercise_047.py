# Module 05.1 — Collections: Lists

## EXERCISE 47 - List Operations
numbers = [10, 20, 30, 40, 50]
numbers.append(60)
numbers
# [10, 20, 30, 40, 50, 60]
numbers.extend([70, 80])
numbers
# [10, 20, 30, 40, 50, 60, 70, 80]
numbers.insert(1, 15)
numbers
# [10, 15, 20, 30, 40, 50, 60, 70, 80]
numbers.remove(30)
numbers
# [10, 15, 20, 40, 50, 60, 70, 80]
numbers.pop
# <built-in method pop of list object at 0x105376700>
numbers
# [10, 15, 20, 40, 50, 60, 70, 80]
numbers.pop()
# 80
numbers
# [10, 15, 20, 40, 50, 60, 70]
