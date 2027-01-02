# Module 08.5 — HTTP & APIs

## EXERCISE 215 - HTTP Client Comparison: `urllib` vs `requests`
import requests

response = requests.get(
    "https://api.example.com/users",
    params={"active": True},
    headers={"Accept": "application/json"},
    timeout=10
)

response.raise_for_status()

users = response.json()

# 1. Który element odpowiada za skonstruowanie query string?
params={"active": True}
# requests bierze przekazany mapping, koduje jego wartości i dołącza query string do URL.

# 2. Czy requests.get() automatycznie oznacza, że HTTP response ma status 2xx?
# Nie.
# requests.get() może zakończyć się na kilka sposobów:

# - 200 OK                    -> Zwraca Response
# - 404 Not                   -> Found	Zwraca Response
# - 500 Internal Server Error -> Zwraca Response
# - Problem z połączeniem     -> ConnectionError
# - Przekroczenie timeoutu    -> Timeout

# HTTPError nie jest automatycznie zgłaszany przez requests.get(). Powstaje dopiero po wywołaniu raise_for_status().
requests.get(url, timeout=10)
# Nie oznacza automatycznie, że cały request musi zakończyć się w ciągu 10 sekund.
# W requests timeout dotyczy przede wszystkim połączenia i oczekiwania na dane (connect/read timeout).
# Nie jest to ogólny limit całkowitego czasu wykonania requestu.
# Duża odpowiedź może być pobierana dłużej, jeśli dane nadal napływają w odpowiednim tempie.

# 3. Co dokładnie robi raise_for_status()?
# - Dla statusów 4xx i 5xx zgłasza requests.HTTPError.
# - Dla statusów bez błędu HTTP nie zgłasza wyjątku.
# Nie wykonuje ponownego requestu, nie naprawia odpowiedzi i nie waliduje body.
# Jest to jawna kontrola statusu HTTP.

# 4. Czy response.json() waliduje strukturę danych względem kontraktu API lub JSON Schema?
# 4.1. Odczytuje response body.
# 4.2. Próbuje zdeserializować JSON.
# 4.3. Zwraca natywny Python object.

# Nie sprawdza:
# - wymaganych pól,
# - typów zgodnych z kontraktem API,
# - zakresów wartości,
# - business rules,
# - zgodności z JSON Schema.
# Możesz oczywiście połączyć requests i jsonschema

# 5. Które operacje nadal należą do odpowiedzialności aplikacji, mimo że korzystamy z requests?
# - Request configuration	<- Poprawny URL, method, headers, params
# - Authentication	      <- Zarządzanie tokenami
# - Error handling	      <- HTTP errors, connection errors
# - Data validation	      <- JSON Schema, business rules
# - Timeout strategy	    <- Dobór odpowiednich limitów
# - Retry strategy	      <- Decyzja, kiedy ponowić request
# - Business logic	      <- Interpretacja otrzymanych danych
# - Security	            <- Ochrona credentials i danych

# Biblioteka upraszcza transport i przetwarzanie komunikatów. Nie zna jednak wymagań biznesowych Twojej aplikacji.