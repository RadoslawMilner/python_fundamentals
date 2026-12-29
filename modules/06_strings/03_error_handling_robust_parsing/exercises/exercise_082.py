# Module 06.3 - Strings: Error Handling & Robust Parsing

## EXERCISE 82 - Robust Data Normalization
records = [
    " Alex ; 32 ; Warsaw ",
    "Maria;28;London",
    "John;abc;Berlin",
    "Peter;-25;Paris",
    "Kate;3.14;Madrid",
    "Bob;28;Athens",
    "Dan;Barcelona",
    "Alice",
    "Dan;38;Chicago;Doctor",
]

# WAZNE IMPORTANT !!!
def converted_records(records):
    # parsing data:
    split_records = [record.split(';') for record in records]
    stripped_split_records = []
    for record in split_records:
        new_list = []
        for field in record:
            new_list.append(field.strip())
        stripped_split_records.append(tuple(new_list))

    records_with_3_fields = [record for record in stripped_split_records if len(record) == 3]

    # transformation data:    
    def convert_age(value):
        try:
            return int(value)
        except ValueError:
            return None

    # validation data:
    converted_records = []
    for record in records_with_3_fields:
        name, age, city = record
        converted_age = convert_age(age)
        if converted_age is None:
            continue
        new_dict = dict(name = name, age = converted_age, city = city)
        converted_records.append(new_dict)

    return converted_records

converted_records(records)
# [{'name': 'Alex', 'age': 32, 'city': 'Warsaw'}, {'name': 'Maria', 'age': 28, 'city': 'London'}, {'name': 'Peter', 'age': -25, 'city': 'Paris'}, {'name': 'Bob', 'age': 28, 'city': 'Athens'}]
