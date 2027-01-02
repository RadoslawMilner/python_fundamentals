# Module 08.5 — HTTP & APIs

## EXERCISE 217 - API Response Validation

# Bash:
# python3 -m venv path/to/venv
# source path/to/venv/bin/activate

# lub:
# python3 -m pip install jsonschema

import requests
from jsonschema import validate, ValidationError

USER_SCHEMA = {
    "type": "object",
    "required": ["id", "name", "username", "email", "address"],
    "properties": {
        "id": {
            "type": "integer",
            # 2. Czy rozumiesz, dlaczego schema validation nie zastępuje business validation?
            # celowo dodałem to tutaj. chciałem poznać dodatkowe mozliwosci tej biblioteki
            # ponadto model modal sprzeczne reguły:
            # - id musi być większe od zera.
            # - Nie zastępuj JSON Schema ręcznymi kontrolami typów.
            "exclusiveMinimum": 0
        },
        "name": {
            "type": "string"
        },
        "username": {
            "type": "string"
        },
        "email": {
            "type": "string",
            "minLength": 1
        },
        "address": {
            "type": "object",
            "required": ["city"],
            "properties": {
                "city": {
                    "type": "string"
                }
            }
        }
    }
}

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=10,
    )

    response.raise_for_status()

    user = response.json()

    print(f"HTTP Status: {response.status_code}")

    validate(instance=user, schema=USER_SCHEMA)

    print(f"ID: {user['id']}")
    print(f"Name: {user['name']}")
    print(f"Username: {user['username']}")
    print(f"Email: {user['email']}")
    print(f"City: {user['address']['city']}")

except requests.HTTPError as error:
    print(f"HTTP error: {error}")

except requests.Timeout as error:
    print(f"Timeout: {error}")

except requests.ConnectionError as error:
    print(f"Connection error: {error}")

except requests.exceptions.JSONDecodeError as error:
    print(f"Invalid JSON: {error}")

except ValidationError as error:
    print(f"Schema validation failed: {error.message}")