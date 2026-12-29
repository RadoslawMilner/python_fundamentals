# Module 05.1 — Collections: Lists

## EXERCISE 48 - List Slicing
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]
first_three = numbers[:3]
# [10, 20, 30]
last_three = numbers[-3:]
# [70, 80, 90]
numbers.index(30)
# 2
numbers.index(70)
# 6
from_i2_to_i6 = numbers[2:7]
# [30, 40, 50, 60, 70]
every_second = numbers[::2]
# [10, 30, 50, 70, 90]
numbers[::1]
# [10, 20, 30, 40, 50, 60, 70, 80, 90]
list_reversed = numbers[::-1]
# [90, 80, 70, 60, 50, 40, 30, 20, 10]
every_second_reversed = numbers[::-2]
# [90, 70, 50, 30, 10]
