# Module 08.5 — HTTP & APIs

## EXERCISE 213 — HTTP response processing

import json
from urllib.request import urlopen

url = "https://jsonplaceholder.typicode.com/users/1"

with urlopen(url) as response:
    status = response.status
    headers = response.headers
    body = response.read()

    decoded_body = body.decode("utf-8")
    data = json.loads(decoded_body)

print(status)
print(headers["Content-Type"])
print(type(body))
print(type(decoded_body))
print(type(data))
print(data["name"])

# 1. HTTP communication
# 1.1. Która instrukcja faktycznie inicjuje komunikację HTTP?
urlopen(url)
# Wywołanie go inicjuje komunikację HTTP i zwraca obiekt response.

# 1.2. Dlaczego response.read() znajduje się wewnątrz with?
# response.read() znajduje się wewnątrz bloku, ponieważ musimy odczytać body, zanim zasób zostanie zamknięty.

# 2. Data processing
# Prześledź wartość body przez kolejne operacje: body → decode() → json.loads()
# Podaj typ danych na każdym etapie.
# - body: bytes
# - decode(): str
# - json.loads(): dict

# 3. HTTP vs Python
# 3.1 Wyjaśnij różnicę między:
# - response.status - zwraca HTTP status code
# - response.headers - zwraca response headers
# - body - odczyt body, tutaj za pomocą python method .read()

# 3.2 Które z nich reprezentują informacje z HTTP response, a które zawierają już dane przetwarzane przez aplikację?
# - informacje z HTTP response: response.status oraz response.headers
# - dane przetwarzane przez aplikację: body

# HTTP response
# ├── Status
# ├── Headers
# └── Body (bytes)
#      └── Application processing
#           ├── Decode
#           └── Deserialize

# 4. Resource management
# 4.1 Co stanie się z obiektem response po opuszczeniu bloku with?
# Po opuszczeniu with obiekt response zostaje zamknięty. Próba ponownego odczytu może zakończyć się wyjątkiem ValueError: read of closed file, zamiast zwrócić b"".
# - Obiekt response nadal istnieje jako Python object.
# - Jego zarządzany zasób jest zamknięty.
# - Nie oznacza to, że wszystkie operacje na obiekcie nadal są dostępne.

# 4.2 Czy data nadal będzie dostępne?
# data pozostaje dostępne, ponieważ jest osobnym obiektem Pythona, utworzonym przed zamknięciem response.

# 5. Critical thinking
# Załóżmy, że serwer zwróci poprawną odpowiedź HTTP 200 OK, ale body zawiera niepoprawny JSON:
# {"name": "John", "age": }
# Która instrukcja zgłosi wyjątek? Jaki wyjątek?
# data = json.loads(decoded_body) zgłosi JSONDecodeError