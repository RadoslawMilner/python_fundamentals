# Module 04.3 - Functions: Advanced Parameters

## EXERCISE 34 - Keyword Arguments (**kwargs)
def describe_person(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

describe_person(name="Alex", age=30, city="Warsaw")
# name Alex
# age 30
# city Warsaw
