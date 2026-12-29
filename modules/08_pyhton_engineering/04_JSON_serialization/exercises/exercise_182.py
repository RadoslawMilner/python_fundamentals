# Module 08.4 — JSON & Serialization

## EXERCISE 182 — json.dump() and json.load(), predcit:

import json

data = {
    'name': 'Alice',
    'age': 30
}

with open('user.json', 'w', encoding='utf-8') as file:
    result = json.dump(data, file, indent=4)

print(result)
# None
print(type(result).__name__)
# NoneType

with open('user.json', 'r', encoding='utf-8') as file:
    loaded_data = json.load(file)

print(loaded_data)
# {
#     'name': 'Alice',
#     'age': 30
# }
print(loaded_data == data)
# True
print(loaded_data is data)
# False

# 2. Co zwraca json.dump()?
# NoneType

# 3. Dlaczego dump() i dumps() mają różne kontrakty zwracanych wartości?
# | Funkcja	      | Zwraca | Działanie |
# | json.dump()   |	None   | Zapisuje do file object |
# | json.dumps()  |	str	   | Zwraca JSON string |

# Różnica wynika z kontraktu API. Jedna funkcja zapisuje wynik, druga zwraca jego tekstową reprezentację.

# 4. Czy json.load() zamyka plik?
# Nie.

# 5. Który element odpowiada za zamknięcie pliku w tym przykładzie?
# context manager, a nie samo open().

# open() tworzy i zwraca obiekt plikowy.

# with zarządza jego lifecycle:
# - wejście do bloku — __enter__();
# - wyjście z bloku — __exit__();
# - zamknięcie pliku.
# json.load() nie zarządza lifecycle przekazanego mu pliku. Korzysta z niego, ale nie zamyka go.

