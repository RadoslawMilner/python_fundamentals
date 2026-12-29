# Module 06.1 - Strings

## EXERCISE 72 - String Parsing
# nearly case from real life. great!
record = "name=Alex;age=32;city=Warsaw;role=Engineer"
# first approach:
pairs = [pair.split('=') for pair in record.split(';')]
new_dict = {pair[0]: pair[1] for pair in pairs}
new_dict
# {'name': 'Alex', 'age': '32', 'city': 'Warsaw', 'role': 'Engineer'}
# second approach:
new_dict = {}
for pair in record.split(';'):
    key, value = pair.split('=')
    new_dict[key] = value

new_dict
# {'name': 'Alex', 'age': '32', 'city': 'Warsaw', 'role': 'Engineer'}
