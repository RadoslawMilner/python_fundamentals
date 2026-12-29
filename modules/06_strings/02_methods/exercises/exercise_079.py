# Module 06.2 - Strings: String Methods

## EXERCISE 79 — Data Normalization Pipeline, next step
records = [
    " Alex ; 32 ; Warsaw ",
    "Maria;28;London",
    " alex ; 32 ; Warsaw ",
    "John;abc;Berlin",
    "Peter;25;Paris",
    "Maria;28;London",
    "Bob;28;Athens"
]

def data_normalization(records):
    def normalize(records):
        splitted_records = [record.split(';') for record in records]
        stripped_split_records = []
        for mini_list in splitted_records:
            new_list = []
            new_tuple = tuple(new_list)
            for record in mini_list:
                new_list.append(record.strip())
            stripped_split_records.append(new_tuple)

        return stripped_split_records

    def validation():
        normalized_records = normalize(records)
        validated_records = []
        seen = set()
        for mini_tuple in normalized_records:
            name, age, city = mini_tuple
            if not age.isdigit() or mini_tuple in seen:
                continue
            mini_dict = dict(name = name, age = int(age), city = city)
            seen.add(mini_tuple)
            validated_records.append(mini_dict)

        return validated_records
    
    return validation()

data_normalization(records)
# [{'name': 'Alex', 'age': 32, 'city': 'Warsaw'}, {'name': 'Maria', 'age': 28, 'city': 'London'}, {'name': 'alex', 'age': 32, 'city': 'Warsaw'}, {'name': 'Peter', 'age': 25, 'city': 'Paris'}, {'name': 'Bob', 'age': 28, 'city': 'Athens'}]
