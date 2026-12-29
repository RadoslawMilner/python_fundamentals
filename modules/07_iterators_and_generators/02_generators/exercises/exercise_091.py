# Module 07.2 — Generators

## EXERCISE 91 - Generator pipeline
records = [100, 200, 300, 400, 500]
def double(numbers):
    for num in numbers:
        yield num * 2
    
def filter_large(numbers):
    for num in numbers:
        if num > 500:
            yield num
    
def add_tax(numbers):
    for num in numbers:
        yield num * 1.23

result = add_tax(filter_large(double(records)))
next(result)
# 738.0
next(result)
# 984.0
next(result)
# 1230.0
next(result)
# Traceback (most recent call last):
#   File "<python-input-5>", line 1, in <module>
#     next(result)
#     ~~~~^^^^^^^^
# StopIteration

# answer to bonus question: Suspends the execution of a specific generator while preserving its state.
