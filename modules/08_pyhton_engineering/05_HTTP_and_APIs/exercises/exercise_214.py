# Module 08.5 — HTTP & APIs

## EXERCISE 214 — Two-stage HTTP client
# 1. Skonstruuj request za pomocą Request().
# 2. Ustaw Accept: application/json.
# 3. Ustaw metodę GET.
# 4. Wyślij request przez urlopen().
# 5. Odczytaj status, headers i body.
# 6. Zdeserializuj JSON.
# 7. Obsłuż HTTPError, odczytując jego status code i body.

import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen

url = "https://jsonplaceholder.typicode.com/users/1"

# 1. Construct request
request = Request(
    url,
    headers={'Accept': 'application/json'},
    method='GET'
)

# 2. Send request
try:
    with urlopen(request) as response:
# 3. Process successful response
        status = response.status
        headers = response.headers
        body = response.read()
        text = body.decode("utf-8")
        data = json.loads(text)

        print(status)
        print(headers)
        print(data)
# 4. Handle HTTPError
except HTTPError as error:
    print(error.code)
    print(error.read())

# 1. Dlaczego Request() i urlopen() są oddzielnymi operacjami?
# Construction i execution są osobnymi operacjami.

# 2. Dlaczego HTTPError może udostępniać read(), mimo że jest wyjątkiem?
# HTTPError zachowuje informacje o otrzymanym HTTP response, mimo że sygnalizuje błąd.

# 3. Dlaczego HTTPError powinien być obsługiwany przed bardziej ogólnym URLError?
# poniewaz wyjatki powinny byc obslugiwane od szczegołu do ogółu.
# Mechanizm wynika z hierarchii dziedziczenia. HTTPError jest podklasą URLError.
try:
    ...
except URLError:
    ...
except HTTPError:
    ...
# Drugi handler byłby nieosiągalny dla HTTPError.