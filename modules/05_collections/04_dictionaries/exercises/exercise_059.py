# Module 05.4 — Collections: Dictionaries

## EXERCISE 59 - Dictionary Basics
person = dict(name = 'Alex', age = 30, city = 'London')
person
# {'name': 'Alex', 'age': 30, 'city': 'London'}
person['name']
# 'Alex'
person['age'] = 31
person
# {'name': 'Alex', 'age': 31, 'city': 'London'}
person['profession'] = 'Engineer'
person
# {'name': 'Alex', 'age': 31, 'city': 'London', 'profession': 'Engineer'}
del person['city']
person
'profession' in person
True
# {'name': 'Alex', 'age': 31, 'profession': 'Engineer'}
person.get('email')
# >>>
