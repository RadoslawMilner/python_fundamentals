# Module 08.4 — JSON & Serialization

## EXERCISE 187 — Unicode encoding - predict:

import json

data = {
    'name': 'Radosław',
    'city': 'Łódź',
    'language': 'Python'
}

default_json = json.dumps(data)
unicode_json = json.dumps(data, ensure_ascii=False)

print(default_json)
{
    "name": "Rados\u0142aw",
    "city": "\u0141\u00f3d\u017a",
    "language": "Python"
}
print(unicode_json)
{
    "name": "Radosław",
    "city": "Łódź",
    "language": "Python"
}

# Czy oba wywołania zwrócą poprawny JSON?
# Różni się reprezentacja tekstowa, nie wartości.

