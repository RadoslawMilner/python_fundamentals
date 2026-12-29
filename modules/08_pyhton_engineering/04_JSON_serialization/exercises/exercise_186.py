# Module 08.4 — JSON & Serialization

## EXERCISE 186 — JSON formatting - predict:

import json

data = {
    'z': 10,
    'a': 20,
    'name': 'Python'
}

compact = json.dumps(data)
formatted = json.dumps(data, indent=4)
sorted_data = json.dumps(data, indent=4, sort_keys=True)

# 1. Czy compact, formatted i sorted_data reprezentują te same dane?
# tak

# 2. Czy formatted zmienia oryginalny dict data?
# nie

# 3. W jakiej kolejności znajdą się klucze w sorted_data?
# a, name, z

# 4. Czy json.loads(formatted) == data zwróci True?
# tak

