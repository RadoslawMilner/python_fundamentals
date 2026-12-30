# Module 08.5 — HTTP & APIs

## EXERCISE 207 — HTTP Requests & Responses: pozostałe headers

# Klient chce pobrać profil użytkownika. Korzysta z token-based authentication i oczekuje odpowiedzi JSON.
# Serwer odpowiada:

# HTTP/1.1 200 OK
# Content-Type: application/json
# Cache-Control: no-store
# Content-Length: 48

# {
#   "id": 42,
#   "username": "radek",
#   "active": true
# }

# 1. Które informacje powinny znaleźć się w request headers klienta?
# np.
# Host: api.example.com
# Authorization: Bearer <token>
# Accept: application/json

# 2. Dlaczego odpowiedź zawiera Content-Type, ale nie musi zawierać Accept?
# - Accept pochodzi od klienta i określa oczekiwany format odpowiedzi.
# - Content-Type w response opisuje format body zwracanego przez serwer.
# Serwer nie musi powtarzać Accept, ponieważ ten header opisuje preferencje klienta, a nie zawartość odpowiedzi.

# 3. Co oznacza Cache-Control: no-store w tym przypadku?
# Cache nie powinien przechowywać tej wiadomości.
# Kolejny request może więc wymagać ponownego pobrania zasobu z serwera, ale zależy to również od zachowania klienta i aplikacji.

# 4. Czy Content-Length określa liczbę znaków JSON, czy liczbę bajtów?
# bajtow
