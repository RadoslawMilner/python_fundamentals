# Module 08.5 — HTTP & APIs

## EXERCISE 216 - Practical HTTP client with requests

import requests

try:
    response = requests.get(
      "https://jsonplaceholder.typicode.com/users",
      params={"address.city": "Gwenborough"},
      timeout=10
    )

    response.raise_for_status()

    users = response.json()

    print(f"HTTP Status: {response.status_code}")

    if not isinstance(users, list):
        raise ValueError('Response data (users) must be a list')

    print(f"Users found: {len(users)}")

    for user in users:
        if not isinstance(user, dict):
            raise TypeError('User must be a dict')
        
        if 'id' not in user:
            raise KeyError('User must has ID')
        elif not isinstance(user['id'], int):
            raise TypeError('User id must be int')

        if 'name' not in user:
            raise KeyError('User must has name')
        elif not isinstance(user['name'], str):
            raise TypeError('User name must be str')

        if 'username' not in user:
            raise KeyError('User must has username')
        elif not isinstance(user['username'], str):
            raise TypeError('User username must be str')

        if 'email' not in user:
            raise KeyError('User must has email')
        elif not isinstance(user['email'], str):
            raise TypeError('User email must be str')

        if 'address' not in user:
            raise KeyError('User must has address')
        elif not isinstance(user['address'], dict):
            raise TypeError('User address must be dict')

        if 'city' not in user['address']:
            raise KeyError('Address must has city')
        elif not isinstance(user['address']['city'], str):
            raise TypeError('Address city must be str')

        print(f"ID: {user['id']}")
        print(f"Name: {user['name']}")
        print(f"Username: {user['username']}")
        print(f"Email: {user['email']}")
        print(f"City: {user['address']['city']}")
        print(f"____________________")

except requests.HTTPError as error:
    print(f"HTTP error: {error}")

except requests.Timeout as error:
    print(f"Timeout: {error}")

except requests.ConnectionError as error:
    print(f"Connection error: {error}")

except requests.exceptions.JSONDecodeError as error:
    print(f"Invalid JSON: {error}")