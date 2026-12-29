# Module 06.3 - Strings: Error Handling & Robust Parsing

## EXERCISE 80 - Exception Basics
int('42')
# 42
int('abc')
# Traceback (most recent call last):
#   File "<python-input-452>", line 1, in <module>
#     int('abc')
#     ~~~^^^^^^^
# ValueError: invalid literal for int() with base 10: 'abc'
try:
    int('42')
except ValueError:
    print('Invalid integer')
# 42

try:
    int('abc')
except ValueError:
    print('Invalid integer')
# Invalid integer

try:
    age = int('abc')
except ValueError:
    print('Invalid integer')
else:
    print(age)
# Invalid integer

try:
    age = int('42')
except ValueError:
    print('Invalid integer')
else:
    print(age)
# 42

try:
    age = int('42')
except ValueError:
    print('Invalid integer')
else:
    print(age)
finally:
    print('Conversion finished')
# 42
# Conversion finished

try:
    age = int('abc')
except ValueError:
    print('Invalid integer')
else:
    print(age)
finally:
    print('Conversion finished')
# Invalid integer
# Conversion finished
