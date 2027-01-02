# Module 08.5 — HTTP & APIs

## 1. Punkt wyjścia — HTTP Fundamentals

Zacznijmy od fundamentu.

https://blog.bytebytego.com/p/http1-vs-http2-vs-http3-a-deep-dive?utm_source=chatgpt.com

### 1.1. Czym właściwie jest HTTP?

HTTP (Hypertext Transfer Protocol) to protokół komunikacyjny określający sposób wymiany wiadomości pomiędzy uczestnikami komunikacji.

Najczęściej spotykany model to:
- Client — inicjuje żądanie.
- Server — przetwarza żądanie i zwraca odpowiedź.

Przykładowo:

```text
Python application
       |
       | HTTP Request
       v
External API Server
       |
       | HTTP Response
       v
Python application
```

Kluczowe rozróżnienie:

HTTP definiuje reguły komunikacji, a nie logikę biznesową aplikacji.

HTTP nie wie, czym jest transakcja finansowa, kurs waluty czy użytkownik. Określa natomiast, jak strony komunikacji przekazują sobie informacje.

### 1.2. HTTP nie jest tym samym co TCP

To istotne rozróżnienie architektoniczne.

HTTP działa na wyższym poziomie abstrakcji niż transport danych.

W uproszczeniu:

```text
Application Layer
    HTTP
     |
     |
     v
Transport Layer
    TCP / QUIC
     |
     |
     v
Network Layer
    IP
     |
     |
     v
Physical / Link Layer
```

Istotne doprecyzowanie:
- HTTP/1.1 i HTTP/2 wykorzystują TCP.
- HTTP/3 wykorzystuje QUIC, który działa nad UDP.

Nie będziemy jeszcze schodzić głęboko w szczegóły TCP, TLS czy QUIC. Najpierw musimy zrozumieć sam model HTTP.

## 1.3. Request–Response model

Prześledźmy hipotetyczną operację pobrania kursów walut.

Klient chce uzyskać dane:
```text
GET /api/exchange-rates
```

Serwer przetwarza żądanie i zwraca odpowiedź:
```text
200 OK
```

oraz dane:
```JSON
{
    "base": "EUR",
    "rates": {
        "PLN": 4.32,
        "USD": 1.08
    }
}
```

W tym przepływie mamy dwie niezależne wiadomości:
1. Request — informacja o tym, czego klient oczekuje.
2. Response — informacja o rezultacie przetworzenia żądania.

**Ważne:** odpowiedź nie musi zawierać danych, o które prosiliśmy. Może również informować o błędzie, braku zasobu lub konieczności uwierzytelnienia.

## 1.4 HTTP jest stateless

To jedno z najważniejszych pojęć.

HTTP jest protokołem bezstanowym (stateless protocol).

Oznacza to, że pojedyncze żądanie nie wymaga, aby protokół automatycznie pamiętał poprzednie żądania tego samego klienta.

Przykład:

```text
Request 1:
GET /api/account
Authorization: Bearer TOKEN
```

```text
Response 1:
200 OK
```

Następnie:

```text
Request 2:
GET /api/transactions
Authorization: Bearer TOKEN
```

Serwer nie musi pamiętać, że wcześniej klient pobierał konto.

Każde żądanie powinno zawierać informacje potrzebne do jego obsługi.

To nie oznacza, że aplikacja serwerowa nie może utrzymywać stanu. Może przechowywać sesje, dane użytkowników czy transakcje. Statelessness dotyczy modelu protokołu, a nie całej architektury aplikacji.

| Warstwa |	Odpowiedzialność |
|-|-|
| HTTP | Model komunikacji request–response bez wymaganego kontekstu poprzednich żądań |
| Application |	Logika biznesowa, zarządzanie użytkownikami, sesjami, uprawnieniami i stanem |

Serwer może przechowywać sesję, ale HTTP nie wymaga, aby kolejne żądanie automatycznie korzystało z poprzedniego kontekstu.

#### Nie oznacza to, że całe wymagane informacje muszą być przesyłane od nowa w każdym żądaniu.

Przykład:

```HTTP
GET /api/transactions HTTP/1.1
Host: api.example.com
Authorization: Bearer eyJ...
```

Token może identyfikować użytkownika lub jego uprawnienia.

Serwer może na jego podstawie odtworzyć kontekst użytkownika, korzystając z własnej bazy danych.

Czyli:
- klient przekazuje informacje identyfikujące kontekst;
- serwer może odtworzyć potrzebny stan;
- HTTP nie przechowuje automatycznie historii poprzednich requestów.

To istotne rozróżnienie między *stateless protocol* a *stateless application*.

## 2. HTTP Requests & Responses

Pierwszy krok: anatomia wiadomości HTTP.

HTTP opiera komunikację na dwóch rodzajach wiadomości:
- Request — wiadomość wysyłana przez klienta do serwera.
- Response — wiadomość wysyłana przez serwer do klienta.

Obie mają podobną strukturę logiczną:
1. Start-line
2. Headers
3. Pusta linia oddzielająca headers od body
4. Opcjonalne message body

### 2.1. HTTP Request

Przykładowy request w HTTP/1.1

```HTTP
GET /api/exchange-rates?currency=EUR HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer abc123
```

Rozłóżmy go na części.

Request line

```HTTP
GET /api/exchange-rates?currency=EUR HTTP/1.1
```

Składa się z trzech elementów:

| Element |	Wartość |	Znaczenie |
|-|-|-|
| Method | `GET` | Operacja, o którą prosi klient |
| Request target | `/api/exchange-rates?currency=EUR` |	Zasób lub cel żądania |
| HTTP version | `HTTP/1.1` | Wersja protokołu |

Headers
```HTTP
Host: api.example.com
Accept: application/json
Authorization: Bearer abc123
```

Headers przekazują dodatkowe informacje dotyczące requestu.
- `Host` — wskazuje host docelowy.
- `Accept` — określa format odpowiedzi akceptowany przez klienta.
- `Authorization` — przekazuje dane uwierzytelniające.

Każdy header ma postać:
```text
Name: Value
```

**Empty line**

Pusta linia oddziela headers od message body.

To element struktury wiadomości, a nie dekoracyjny odstęp.

**Message body**

Request może zawierać body, ale nie musi.

Przykładowo `GET` zwykle nie potrzebuje body. Natomiast `POST` często przesyła dane:

```HTTP
POST /api/exchange-rates HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{
  "base_currency": "EUR",
  "target_currency": "PLN"
}
```

### 2.1. HTTP Response

Serwer odpowiada wiadomością o analogicznej strukturze.

Przykład:

```HTTP
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 42

{
  "currency": "EUR",
  "rate": 4.27
}
```

**Status line**

```HTTP
HTTP/1.1 200 OK
```

W HTTP/1.1 zawiera trzy elementy:

| Element |	Wartość	| Znaczenie |
|-|-|-|
| HTTP | version	| `HTTP/1.1` |	Wersja protokołu |
| Status code |	`200` |	Wynik obsługi requestu |
| Reason phrase |	`OK` |	Tekstowy opis statusu |

Najważniejszy jest status code. `OK` to opis, a nie mechanizm decydujący o powodzeniu operacji.

**Response headers**

```HTTP
Content-Type: application/json
Content-Length: 42
```

Przekazują informacje o odpowiedzi:
- `Content-Type` — format reprezentacji przesyłanej w body.
- `Content-Length` — długość body wyrażona w bajtach.

**Response body**
```JSON
{
  "currency": "EUR",
  "rate": 4.27
}
```

To właściwa zawartość odpowiedzi. Może zawierać JSON, HTML, tekst, dane binarne lub nie występować wcale.

### 2.3. Ważne rozróżnienie: HTTP/1.1 vs HTTP/2 i HTTP/3

Powyższe przykłady pokazują tekstową reprezentację wiadomości HTTP/1.1.

Nie należy zakładać, że HTTP/2 i HTTP/3 przesyłają dokładnie taki tekst.
- HTTP/1.1 wykorzystuje tekstową składnię wiadomości.
- HTTP/2 wykorzystuje binarny framing.
- HTTP/3 również wykorzystuje binarny framing, oparty na QUIC.

Semantyka requestów, odpowiedzi, metod, statusów i headers pozostaje zasadniczo wspólna. Zmienia się sposób transportowania wiadomości.

To istotne rozróżnienie: **HTTP nie jest po prostu tekstem wysyłanym przez sieć.**

### 2.4. Model mentalny

Przy analizowaniu HTTP requestu myśl o nim jako o zestawie informacji.

Request:
- What? — Method
- Where? — Request target
- Which protocol? — HTTP version
- Additional context? — Headers
- What data? — Body

Response odpowiada na analogiczne pytania.

Response:
- Which protocol? — HTTP version
- What happened? — Status code
- What additional information? — Headers
- What did the server return? — Body

To fundament, który później wykorzystamy podczas pracy z Python HTTP clients.

## 3. HTTP Requests & Responses: Headers

Zacznijmy od dwóch headers, które często są mylone: `Content-Type` i `Accept`.

### 3.1. `Content-Type` — co wysyłam?

Informuje odbiorcę, jaki format danych znajduje się w message body.

Przykład requestu:

```HTTP
POST /api/transactions HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
  "amount": 150.50,
  "currency": "PLN"
}
```

Klient informuje serwer -> Body tego requestu zawiera dane w formacie JSON.

Serwer wykorzystuje tę informację, aby odpowiednio zinterpretować przesłane dane.

### 3.2. `Accept` — co chcę otrzymać?

Informuje serwer, jakie formaty odpowiedzi klient jest w stanie zaakceptować.

Przykład:
```HTTP
GET /api/transactions HTTP/1.1
Host: api.example.com
Accept: application/json
```

Klient informuje serwer -> Preferuję odpowiedź w formacie JSON.

Serwer może uwzględnić tę preferencję podczas wyboru reprezentacji odpowiedzi.

### 3.3. Porównanie

| Header |	Kierunek informacji	| Znaczenie |
|-|-|-|
| `Content-Type` |	Opisuje własne body	| Jaki format wysyłam? |
| `Accept` |	Określa oczekiwanie klienta	| Jaki format odpowiedzi akceptuję? |

Ważne: oba headers mogą występować w jednym request.

```HTTP
POST /api/transactions HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{
  "amount": 150.50,
  "currency": "PLN"
}
```

Klient wysyła JSON i oczekuje JSON w odpowiedzi.

Serwer może odpowiedzieć:

```HTTP
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": 123,
  "status": "created"
}
```

### 3.4. MIME types / Media types

Kilka popularnych wartości:

| Media type | Zastosowanie |
|-|-|
| `application/json`	 | `JSON` |
| `application/xml`	 | `XML` |
| `text/html`	 | `HTML` |
| `text/plain`	| Zwykły tekst |
| `application/pdf`	 | PDF |
| `application/octet-stream`	| Ogólne dane binarne |

Warto również znać `Content-Encoding`, który opisuje kodowanie zawartości, np. kompresję `gzip`. Nie jest tym samym co `Content-Type`.

## 4. HTTP Requests & Responses: pozostałe headers

`Content-Type` i `Accept` mamy opanowane. Teraz kolejne headers, które mają istotne znaczenie podczas integracji z API.

### 4.1. `Authorization`

Służy do przekazywania informacji uwierzytelniających.

Przykład:

```HTTP
GET /api/user/profile HTTP/1.1
Host: api.example.com
Authorization: Bearer eyJhbGciOi...
Accept: application/json
```

`Bearer` to scheme określający sposób przekazania credentials. W tym przypadku jest to token.

Typowy przepływ:
1. Klient otrzymuje token, np. po uwierzytelnieniu.
2. Przechowuje go zgodnie z przyjętym modelem bezpieczeństwa.
3. Dołącza go do kolejnych requestów.
4. Serwer weryfikuje token i podejmuje decyzję o dostępie.

Istotne: samo przesłanie tokenu nie gwarantuje dostępu. Serwer musi go zweryfikować.

### 4.2. `Host`

W HTTP/1.1 wskazuje host docelowy.

```HTTP
GET /products HTTP/1.1
Host: api.example.com
```

Dlaczego jest potrzebny?

Jeden serwer może obsługiwać wiele domen. `Host` pozwala rozróżnić, do której domeny skierowany jest request.

To jeden z mechanizmów wykorzystywanych przez virtual hosting.

### 4.3. `User-Agent`

Identyfikuje klienta wysyłającego request

```HTTP
User-Agent: Python/3.13
```

Może zawierać informacje o aplikacji, bibliotece HTTP, systemie operacyjnym lub przeglądarce.

Serwery mogą wykorzystywać te informacje do diagnostyki, analityki lub dostosowania zachowania.

Nie należy jednak traktować `User-Agent` jako wiarygodnego mechanizmu identyfikacji użytkownika — można go łatwo zmienić.

### 4.4 `Cache-Control`

Kontroluje zachowanie cache HTTP.

Przykłady:
```HTTP
Cache-Control: no-cache
```

Oznacza, że przechowywana odpowiedź wymaga rewalidacji przed ponownym użyciem.

```HTTP
Cache-Control: no-store
```

Oznacza, że cache nie powinien przechowywać tej wiadomości.

Ważne rozróżnienie: `no-cache` nie oznacza tego samego co `no-store`.

Cache jest istotnym elementem HTTP, szczególnie gdy aplikacja wielokrotnie pobiera te same zasoby.

### 4.5. `Set-Cookie` i `Cookie`

Te dwa headers dobrze pokazują, jak aplikacja może realizować sesje użytkowników na stateless HTTP.

Serwer może wysłać:

```HTTP
HTTP/1.1 200 OK
Set-Cookie: session_id=abc123; HttpOnly; Secure; SameSite=Lax
Content-Type: application/json

{"authenticated": true}
```

Klient zapisuje cookie i może przesłać je w kolejnym requeście:

```HTTP
GET /api/user/profile HTTP/1.1
Host: api.example.com
Cookie: session_id=abc123
Accept: application/json
```

Serwer wykorzystuje session_id, aby odnaleźć odpowiedni kontekst sesji.

Zwróć uwagę na podział odpowiedzialności:
- `Set-Cookie` — serwer instruuje klienta, aby zapisał cookie.
- `Cookie` — klient przesyła zapisane cookie do serwera.

To nie zmienia statelessness HTTP. Mechanizm sesji jest realizowany przez aplikację i współpracujące z nią komponenty.

### 4.6. Podsumowanie headers

| Header | Główna odpowiedzialność |
| `Host`	| Host docelowy |
| `Accept` |Akceptowane formaty odpowiedzi |
| `Content-Type` |	Format body |
| `Authorization`	 |Dane uwierzytelniające |
| `User-Agent` |	Identyfikacja klienta |
| `Cache-Control` |	Polityka cache |
| `Cookie` |Przesłanie cookies |
| `Set-Cookie` |	Ustawienie cookies |
| `Content-Encoding` |	Kodowanie zawartości, np. gzip |

Nie musisz zapamiętywać wszystkich headers. Ważniejsze jest rozumienie ich odpowiedzialności i umiejętność odczytania ich znaczenia w konkretnym request/response.

## 4. HTTP Methods & Status Codes

### 4.1. HTTP Methods

HTTP method określa semantykę operacji, którą klient chce wykonać na zasobie.

```text
Przykładowy endpoint:
/api/users/42
```

Możemy wykonać na nim różne operacje, wykorzystując różne HTTP methods.

| Method | Typowe zastosowanie |
| `GET` |	Pobranie zasobu |
| `POST` |	Utworzenie zasobu lub wykonanie operacji |
| `PUT` |	Zastąpienie reprezentacji zasobu |
| `PATCH` |	Częściowa modyfikacja zasobu |
| `DELETE` |	Usunięcie zasobu |

Ważne: HTTP nie narzuca, że każdy endpoint musi implementować wszystkie te metody. To część kontraktu API.

### 4.2. GET

Pobiera reprezentację zasobu.

```HTTP
GET /api/users/42 HTTP/1.1
Host: api.example.com
Accept: application/json
```

Przykładowa odpowiedź:

```HTTP
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": 42,
  "username": "radek",
  "active": true
}
```

Typowe właściwości:
- Pobieranie danych.
- Nie powinno powodować zamierzonej zmiany stanu zasobu.
- Może być cache'owany.
- Jest metodą safe i idempotent.

### 4.3. POST

Najczęściej służy do tworzenia zasobów lub wykonywania operacji.

Przykład utworzenia użytkownika:

```HTTP
POST /api/users HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{
  "username": "radek",
  "active": true
}
```

Odpowiedź:

```HTTP
HTTP/1.1 201 Created
Content-Type: application/json

{
  "id": 43,
  "username": "radek",
  "active": true
}
```

Typowe właściwości:
- Często zawiera request body.
- Może powodować zmianę stanu serwera.
- Nie jest metodą safe.
- Domyślnie nie jest idempotent.

`POST` nie oznacza wyłącznie tworzenia zasobów. Może również uruchamiać procesy, wykonywać operacje biznesowe lub przesyłać dane do przetworzenia.

### 4.4. PUT

Służy do utworzenia lub zastąpienia stanu zasobu pod wskazanym URI.

Przykład:

```HTTP
PUT /api/users/42 HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
  "username": "radek",
  "active": false
}
```

Załóżmy, że zasób wcześniej wyglądał tak:

```JSON
{
  "id": 42,
  "username": "radek",
  "active": true,
  "role": "admin"
}
```

Po zastąpieniu reprezentacji może wyglądać tak:

```JSON
{
  "id": 42,
  "username": "radek",
  "active": false
}
```

Pole role nie zostało przesłane, więc w modelu pełnego zastąpienia nie powinno być automatycznie zachowane.

**To ważna różnica względem `PATCH`.**

`PUT` jest idempotent, ale nie jest safe.

### 4.5. `PATCH`

Służy do częściowej modyfikacji zasobu.

Przykład:

```HTTP
PATCH /api/users/42 HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
  "active": false
}
```

W tym przypadku zmieniamy tylko `active`.

Pozostałe pola powinny pozostać bez zmian.

Ważne: `PATCH` nie ma jednej uniwersalnej składni body. API może używać różnych formatów, np. JSON Merge Patch lub JSON Patch.

**`PATCH` nie jest automatycznie idempotent.** Zależy to od semantyki konkretnej operacji.

### 4.6. `DELETE`

Usuwa wskazany zasób.

```HTTP
DELETE /api/users/42 HTTP/1.1
Host: api.example.com
```

Przykładowa odpowiedź:

```HTTP
HTTP/1.1 204 No Content
```

Nie ma potrzeby zwracania body, jeżeli operacja zakończyła się powodzeniem i serwer nie ma dodatkowych danych do przekazania.

`DELETE` jest idempotent, ale nie jest safe.

### 4.7. Safe methods vs Idempotent methods

To dwa fundamentalne pojęcia. Nie należy ich utożsamiać.

#### Safe method

Metoda jest safe, jeśli jej zamierzonym efektem nie jest zmiana stanu serwera.

Przykład: GET powinien pobierać dane, a nie usuwać użytkownika czy naliczać opłatę.

#### Idempotent method

Metoda jest idempotent, jeśli wielokrotne wykonanie identycznego requestu ma taki sam zamierzony efekt na stan serwera jak wykonanie go jeden raz.

Przykład:
DELETE /api/users/42 HTTP/1.1

Pierwszy request usuwa użytkownika.

Drugi request może zwrócić `404 Not Found`, ponieważ zasób już nie istnieje.

Czy to oznacza, że `DELETE` nie jest idempotent?

Nie.

Idempotency dotyczy zamierzonego efektu na stan serwera, a nie identyczności odpowiedzi HTTP.

#### Zestawienie

| Method |	Safe |	Idempotent |
|-|-|-|
| `GET` |	Tak |	Tak |
| `POST` |	Nie |	Nie, domyślnie |
| `PUT` |	Nie |	Tak |
| `PATCH` |	Nie |	Nie, niekoniecznie |
| `DELETE` |	Nie |	Tak |

To zestawienie opisuje semantykę metod według HTTP. Konkretna implementacja API powinna przestrzegać tych zasad.

### 4.8. Dlaczego idempotency jest ważne w praktyce?

Wyobraź sobie integrację z API płatności.

Klient wysyła:

```HTTP
POST /api/payments HTTP/1.1
Host: payments.example.com
Content-Type: application/json

{
  "amount": 100,
  "currency": "PLN"
}
```

Serwer przetwarza płatność, ale po drodze występuje problem sieciowy. Klient nie otrzymuje odpowiedzi.

Nie wie, czy:
- request nie dotarł do serwera,
- request dotarł, ale operacja się nie wykonała,
- płatność została wykonana, ale response nie dotarł do klienta.

Ponowienie `POST` może spowodować utworzenie drugiej płatności.

Dlatego API płatnicze często implementują idempotency keys:

```HTTP
POST /api/payments HTTP/1.1
Host: payments.example.com
Content-Type: application/json
Idempotency-Key: payment-12345

{
  "amount": 100,
  "currency": "PLN"
}
```

Serwer rozpoznaje ponowienie operacji na podstawie klucza i może zwrócić rezultat wcześniejszego wykonania zamiast ponownie przetwarzać płatność.

To mechanizm implementowany przez API, a nie automatyczna właściwość HTTP `POST`.

## 5. HTTP Status Codes

Przechodzimy do drugiej części HTTP semantics: status codes.

W poprzedniej części poznaliśmy metody HTTP, które określają intencję klienta. Status code informuje natomiast o wyniku obsługi requestu przez serwer.

Przykład:

```HTTP
GET /api/users/42 HTTP/1.1
Host: api.example.com
Accept: application/json
```

Odpowiedź:

```HTTP
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": 42,
  "username": "radek"
}
```

`200` informuje klienta, że request został pomyślnie obsłużony.

### 5.1. Klasy status codes

HTTP definiuje pięć głównych klas odpowiedzi.

| Klasa |	Znaczenie |
|-|-|
| `1xx` |	Informational |
| `2xx` |	Success |
| `3xx` |	Redirection |
| `4xx` |	Client Error |
| `5xx` |	Server Error |

Nie musisz na początku znać wszystkich kodów. Ważniejsze jest zrozumienie, co reprezentuje każda klasa.

<span style="font-size:24px">HTTP response lifecycle</span>

```
1. 1xx — Informational
   Serwer przekazuje informację o trwającym procesie komunikacji.
 |
 ▼ 
2. 2xx — Success
   Request został pomyślnie obsłużony.
 |
 ▼
3. 3xx — Redirection
   Klient musi wykonać dodatkowe działanie, zwykle związane z innym URI.
 |
 ▼
4. 4xx — Client Error
   Wystąpił problem związany z requestem klienta.
 |
 ▼
5. 5xx — Server Error
   Serwer nie był w stanie poprawnie obsłużyć prawidłowo otrzymanego requestu.
```

### 5.2. Najważniejsze kody 2xx

| Status |Znaczenie | Typowy przypadek |
|-|-|-|
| `200 OK` | Sukces | Pobranie danych, udana operacja |
| `201 Created` |	Utworzono zasób |	POST tworzący użytkownika |
| `202 Accepted` |	Przyjęto do przetwarzania |	Asynchroniczne zadanie |
| `204 No Content` | Sukces bez body |	Udana aktualizacja lub usunięcie |

Zwróć uwagę na `202 Accepted`.

Nie oznacza, że operacja została zakończona. Oznacza, że serwer przyjął request do przetwarzania.

Przykład:

```HTTP
POST /api/reports HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
  "report_type": "annual"
}
```

Odpowiedź

```HTTP
HTTP/1.1 202 Accepted
Content-Type: application/json

{
  "job_id": "job-123",
  "status": "queued"
}
```

Serwer przyjął zadanie, ale raport może być jeszcze generowany.

To częsty wzorzec w systemach wykorzystujących background jobs i kolejki.

### 5.3. Najważniejsze kody 4xx

Tutaj warto szczególnie dobrze zrozumieć różnice.

| Status |	Znaczenie |	Przykład |
| `400 Bad Request` | Nieprawidłowy request |	Błędna składnia lub niepoprawne dane requestu |
| `401 Unauthorized` | Brak prawidłowego uwierzytelnienia |	Brak lub nieważny token |
| `403 Forbidden`	| Odmowa dostępu	| Użytkownik nie ma wymaganych uprawnień |
| `404 Not Found`	| Zasób nie został znaleziony |	Nieistniejący użytkownik |
| `409 Conflict` |Konflikt ze stanem zasobu	| Próba utworzenia duplikatu |
| `422 Unprocessable Content` |	Nie można przetworzyć zawartości requestu |	Dane są zrozumiałe, ale nie przechodzą walidacji semantycznej |

### 5.4 401 vs 403

To szczególnie ważne rozróżnienie.

**401 — Authentication problem**

Serwer nie ma prawidłowego uwierzytelnienia klienta.

**403 — Authorization problem**

Serwer zna tożsamość klienta, ale nie pozwala mu wykonać operacji.

Przykład z aplikacji:
- Użytkownik nie przesłał tokenu — `401`.
- Użytkownik jest zalogowany, ale nie ma uprawnień administratora — `403`.

**Warto pamiętać**, że rzeczywiste API czasem celowo zwraca `404` zamiast `403`, aby nie ujawniać istnienia chronionego zasobu.

### 5.5 400 vs 422

Przykład (Request):

```HTTP
POST /api/users HTTP/1.1
Host: api.example.com
Content-Type: application/json

{
  "email": "invalid-email",
  "age": -5
}
```

Serwer może poprawnie sparsować JSON, ale odrzucić dane podczas walidacji.

W takim przypadku `422` może być odpowiednim statusem.

Jeżeli natomiast JSON zawiera niepoprawną składnię, np. brak zamykającego nawiasu, odpowiednim statusem może być `400`.

Nie jest to jednak sztywna reguła dla każdego API. Ostateczne zachowanie zależy od kontraktu i implementacji.

### 5.6. Najważniejsze kody 5xx

| Status |	Znaczenie	Przykład |
| `500 Internal Server Error` |	Nieoczekiwany błąd serwera |	Unhandled exception |
| `502 Bad Gateway`	| Nieprawidłowa odpowiedź upstream	| Problem z usługą zależną |
| `503 Service Unavailable` |	Serwer tymczasowo niedostępny |	Przeciążenie lub maintenance |
| `504 Gateway Timeout`	| Timeout upstream | Zależna usługa nie odpowiedziała na czas |

W systemach rozproszonych szczególnie ważne są `502`, `503` i `504`.

Przykładowo:

```text
Python Client
     |
     v
API Gateway
     |
     v
Internal Service
```

Jeżeli Internal Service nie odpowiada na czas, API Gateway może zwrócić `504 Gateway Timeout`.

Nie oznacza to automatycznie, że sam gateway ma problem.

### 5.7. Status code a rzeczywisty wynik operacji

Status code nie jest pełnym opisem wyniku biznesowego operacji.

Przykład:
```HTTP
HTTP/1.1 200 OK
Content-Type: application/json

{
  "payment_status": "declined",
  "reason": "insufficient_funds"
}
```

Na poziomie HTTP request został poprawnie obsłużony.

Na poziomie biznesowym płatność została odrzucona.

To dwa różne poziomy informacji:
- HTTP status — wynik obsługi komunikatu HTTP.
- Response body — dodatkowe informacje, w tym wynik operacji biznesowej.

Dlatego podczas integracji z API należy analizować zarówno status code, jak i response body.

## 6. Headers, Parameters & Payloads

### 6.1. Trzy sposoby przekazywania danych

HTTP request może przekazywać informacje na kilka sposobów:

| Mechanizm |	Gdzie znajdują się dane? |	Typowe zastosowanie |
|-|-|-|
| Path parameters |	URL path |	Identyfikacja zasobu |
| Query parameters |	URL query string |	Filtrowanie, sortowanie, paginacja |
| Headers	| Request headers |	Metadata, authentication, content negotiation |
| Body / Payload |	Message body |	Dane do utworzenia lub modyfikacji |

Przyjrzyjmy się każdemu z nich.

### 6.2. Path parameters

Path parameter identyfikuje konkretny zasób lub jego część.

```HTTP
GET /api/users/42 HTTP/1.1
Host: api.example.com
Accept: application/json
```

Tutaj:
```
/api/users/42
           ^^
           ID
```

`42` jest identyfikatorem użytkownika.

W Rails route może wyglądać tak:
```Ruby
resources :users, only: [:show]
```

A controller:
```Ruby
def show
  @user = User.find(params[:id])
end
```

Rails udostępnia wartość `42` przez `params[:id]`.

Warto zauważyć, że path parameters są częścią URL, a nie osobnym elementem składni HTTP.

### 6.3. Query parameters

Query parameters przekazują dodatkowe kryteria dotyczące requestu.

Przykład:

```HTTP
GET /api/users?active=true&role=admin&page=2 HTTP/1.1
Host: api.example.com
Accept: application/json
```

Struktura URL:

```text
/api/users?active=true&role=admin&page=2
           |                           |
           +------ query string -------+
```

Poszczególne parametry:

| Parameter |	Value |
| `active` |	`true` |
| `role` |	`admin` |
| `page` |	`2` |

Typowe zastosowania:
- Filtering
- Sorting
- Pagination
- Searching

Przykładowy endpoint:
```text
GET /api/transactions?status=completed&sort=created_at&page=3
```

Można go interpretować jako:

Pobierz transakcje o statusie `completed`, posortuj według `created_at` i zwróć trzecią stronę wyników.

**Ważne:** query parameters są częścią URL. Nie są tym samym co headers ani request body.

### 6.4. Headers

Headers przekazują metadata dotyczące requestu i response'u.

Przykład:

```HTTP
GET /api/users/42 HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer abc123
User-Agent: Python/3.13
```

Tutaj:
- `Host` — host docelowy.
- `Accept` — oczekiwany format odpowiedzi.
- `Authorization` — credentials.
- `User-Agent` — identyfikacja klienta.

Headers nie służą standardowo do przekazywania głównego payloadu biznesowego.

Oczywiście można przesyłać w nich różne dodatkowe informacje, ale warto zachować rozdział odpowiedzialności.

### 6.5. Request body / Payload

Body zawiera dane przesyłane do serwera.

Przykład:

```HTTP
POST /api/users HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json

{
  "username": "radek",
  "email": "radek@example.com",
  "active": true
}
```

Body:

```JSON
{
  "username": "radek",
  "email": "radek@example.com",
  "active": true
}
```

Header:

```HTTP
Content-Type: application/json
```

informuje serwer o formacie przesłanych danych.

To ważne, ponieważ body nie musi zawierać JSON.

Może zawierać:
- JSON,
- XML,
- zwykły tekst,
- dane formularza,
- dane binarne,
- pliki.

Format zależy od kontraktu API i odpowiedniego media type.

### 6.6. URL encoding

Query parameters mogą zawierać znaki specjalne, spacje i inne wartości wymagające kodowania.

Przykład:
```text
/api/users?search=John Doe
```

Nie jest to poprawna reprezentacja URL w surowej postaci.

Po odpowiednim kodowaniu:
```text
/api/users?search=John%20Doe
```

Przykładowe znaki:
| Character |	Encoded |
|-|-|
| Space |	`%20` |
| `@` |	`%40` |
| `&` |	`%26` |
| `+` |	`%2B` |

Dlaczego to ważne?

Załóżmy, że chcesz wyszukać:
```text
email = radek+test@example.com
```

Jeżeli `+` zostanie niepoprawnie zinterpretowany podczas parsowania query string, możesz otrzymać inną wartość niż zamierzona.

Dlatego w praktyce należy korzystać z mechanizmów URL encoding udostępnianych przez biblioteki, zamiast ręcznie budować query string.

### 6.7. Kompletny request

Połączmy wszystko w jeden przykład.

Załóżmy, że chcemy pobrać transakcje użytkownika `42`, które mają status `completed`, z drugiej strony wyników.

```HTTP
GET /api/users/42/transactions?status=completed&page=2 HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer abc123
User-Agent: Python/3.13
```

Rozkład:
| Element |	Wartość |	Odpowiedzialność |
|-|-|-|
| Method |	`GET`	| Pobranie danych |
| Path |	`/api/users/42/transactions` |	Zasób i użytkownik |
| Query |	`status=completed&page=2`	| Filtrowanie i paginacja |
| Host |	`api.example.com`	| Host docelowy |
| Accept |	`application/json` |	Preferowany format response |
| Authorization |	Bearer token |	Uwierzytelnienie |

Serwer może odpowiedzieć:

```HTTP
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store

{
  "page": 2,
  "total_pages": 5,
  "transactions": [
    {
      "id": 101,
      "amount": 150.00,
      "status": "completed"
    },
    {
      "id": 102,
      "amount": 250.00,
      "status": "completed"
    }
  ]
}
```

Zwróć uwagę, że dane wejściowe i wyjściowe mają różne miejsca w komunikacie:
- Path i query określają, czego szukamy.
- Headers opisują kontekst komunikacji.
- Response body zawiera zwrócone dane.

### 6.8.URL vs Body

Można zapytać, dlaczego nie przekazywać wszystkich parametrów w body?

Przykładowo zamiast:

```HTTP
GET /api/users?role=admin HTTP/1.1
```

użyć:

```HTTP
POST /api/users/search HTTP/1.1
Content-Type: application/json

{
  "role": "admin"
}
```

Oba podejścia mogą być użyteczne, ale mają różną semantykę.

GET z query parameters jest naturalnym wyborem dla odczytu i filtrowania zasobów.

POST z body może być przydatny, gdy:
- kryteria wyszukiwania są bardzo rozbudowane,
- struktura danych jest zagnieżdżona,
- query string byłby niepraktyczny,
- API definiuje osobny endpoint wyszukiwania.

Nie należy jednak używać POST tylko dlatego, że łatwiej przesłać JSON.

## 7. REST API Architecture

### 7.1. Czym jest REST?

REST (Representational State Transfer) to styl architektoniczny opisujący sposób projektowania systemów rozproszonych.

Nie jest:
- protokołem komunikacyjnym,
- biblioteką,
- frameworkiem,
- formatem danych.

REST wykorzystuje istniejące mechanizmy komunikacyjne, najczęściej HTTP.

API zaprojektowane zgodnie z zasadami REST nazywamy RESTful API.

### 7.2. Resources

Centralnym pojęciem REST jest resource.

Resource reprezentuje obiekt lub koncept dostępny przez API.

Przykłady:
```text
/users
/users/42
/transactions
/transactions/101
/consultations/15
```

Możemy wyróżnić:
| URI	| Resource |
|-|-|
| `/users` |	Collection of users |
| `/users/42` |	Individual user |
| `/transactions` |	Collection of transactions |
| `/transactions/101` |	Individual transaction |

Resource nie musi odpowiadać bezpośrednio tabeli w bazie danych.

Może reprezentować:
- obiekt domenowy,
- agregat,
- kolekcję,
- wynik obliczenia,
- koncept biznesowy.

To ważne rozróżnienie. API nie musi ujawniać wewnętrznej struktury bazy danych.

### 7.3. Resource vs Representation

To jedno z najważniejszych pojęć REST.

Resource to koncept identyfikowany przez URI.

Representation to konkretna reprezentacja tego zasobu przesyłana między klientem i serwerem.

Przykład:
```HTTP
GET /api/users/42 HTTP/1.1
Host: api.example.com
Accept: application/json
```

Response:
```HTTP
HTTP/1.1 200 OK
Content-Type: application/json

{
  "id": 42,
  "username": "radek",
  "active": true
}
```

Resource:
```text
/api/users/42
```

Representation:
```JSON
{
  "id": 42,
  "username": "radek",
  "active": true
}
```

Ten sam resource może mieć różne representations.

Przykładowo:
- JSON,
- XML,
- HTML.

Resource pozostaje ten sam, ale sposób jego reprezentacji może się różnić.

### 7.4. URI design

RESTful API powinno identyfikować zasoby za pomocą URI.

Przykładowy zestaw endpointów:

| Method |	URI	| Operation |
| GET |	`/users` |	Pobierz użytkowników |
| GET |	`/users/42` |	Pobierz konkretnego użytkownika |
| POST |	`/users` | Utwórz użytkownika |
| PUT |	`/users/42`	| Zastąp reprezentację użytkownika |
| PATCH |	`/users/42`	| Częściowo zmodyfikuj użytkownika |
| DELETE |	`/users/42`	| Usuń użytkownika |

Zwróć uwagę na konwencję:

URI identyfikuje zasób, a HTTP method określa operację.

Dlatego zazwyczaj preferujemy:
```text
POST /users
```

zamiast:

```text
POST /create-user
```

Podobnie:

```text
DELETE /users/42
```

zamiast:

```text:
GET /delete-user/42
```

Nie oznacza to, że każdy endpoint musi być rzeczownikiem. Istnieją operacje domenowe, które trudno modelować jako zwykłe CRUD resources. REST nie wymaga sztucznego dopasowywania wszystkiego do CRUD.

### 7.5. REST constraints

REST definiuje sześć głównych constraints.

Nie wszystkie API wykorzystujące JSON i HTTP są RESTful.

---

1. Client–Server

    Oddzielenie odpowiedzialności klienta i serwera.

    Klient odpowiada za interfejs i interakcję z użytkownikiem. Serwer odpowiada za dane i logikę biznesową.

---

2. Stateless

    Każdy request powinien zawierać informacje potrzebne do jego obsługi.

    Serwer nie powinien polegać na przechowywanym kontekście poprzednich requestów klienta.

---

3. Cacheable

    Response powinien określać, czy i w jaki sposób może być cache'owany.

    Cache może poprawić wydajność i ograniczyć liczbę requestów.

---

4. Uniform Interface

    Jednolity interfejs komunikacji między komponentami.

    Obejmuje m.in. identyfikację zasobów, manipulowanie nimi przez representations i self-descriptive messages.

---

5. Layered System

    Klient nie musi wiedzieć, czy komunikuje się bezpośrednio z serwerem docelowym, czy przez pośrednie warstwy.

    Przykładowo:
    ```text
    Client → API Gateway → Service → Database
    ```

---

6. Code on Demand (optional)

    Serwer może opcjonalnie dostarczyć wykonywalny kod klientowi.

    Przykładem może być JavaScript przesyłany do przeglądarki.

---

Najważniejszy praktyczny wniosek: REST to nie tylko odpowiednie nazwanie endpointów. To zestaw zasad dotyczących architektury całego systemu.

### 7.6. REST API a Rails

Wróćmy do znajomego obszaru.

Rails oferuje konwencje, które naturalnie wspierają projektowanie API opartego na zasobach.

Przykład:
```Ruby
resources :users
```

Generuje standardowe routes:

```text
GET     /users
POST    /users
GET     /users/:id
PATCH   /users/:id
PUT     /users/:id
DELETE  /users/:id
```

Rails pomaga zachować spójność między:
- URI,
- HTTP methods,
- controller actions,
- routingiem.

Ale ważne zastrzeżenie:

Wykorzystanie resources w Rails nie gwarantuje, że aplikacja jest RESTful.

Framework może wygenerować odpowiednie routes, ale to implementacja musi przestrzegać semantyki HTTP i zasad architektonicznych.

Podobnie API może używać JSON, HTTP i standardowych metod, a mimo to nie spełniać wszystkich REST constraints.

### 7.7. REST vs RPC

Warto poznać jeszcze jeden styl projektowania API.

RPC (Remote Procedure Call) koncentruje się na wywoływaniu operacji.

Przykład:
```text
POST /api/users/42/activate
POST /api/users/42/deactivate
POST /api/transactions/101/refund
```

W przeciwieństwie do klasycznego podejścia resource-oriented, endpointy reprezentują tutaj operacje.

| REST-oriented |	RPC-oriented |
|-|-|
| PATCH /users/42 |	POST /users/42/activate |
| DELETE /users/42 |	POST /users/42/delete |
| POST /transactions |	POST /transactions/101/refund |

To uproszczone porównanie. W praktyce API często łączą oba podejścia.

Nie należy traktować RPC jako błędnej architektury. Niektóre operacje biznesowe są po prostu naturalniejsze jako jawne commands.

Przykładowo refund payment nie zawsze jest zwykłą aktualizacją pola status.

### 7.8. Najważniejsze wnioski

1. REST jest stylem architektonicznym, nie protokołem.
2. Resource jest identyfikowany przez URI.
3. Representation to sposób przedstawienia zasobu.
4. HTTP methods określają semantykę operacji.
5. REST definiuje sześć constraints.
6. Rails resources wspiera konwencje REST, ale nie gwarantuje poprawnej architektury.
7. REST i RPC mogą współistnieć w jednym API.

## 8. Python HTTP Clients

Przechodzimy od teorii HTTP do praktycznej komunikacji z API przy użyciu Pythona.

Zaczniemy od `urllib`, czyli modułu dostępnego w Python Standard Library. Dopiero później przejdziemy do `requests` i `httpx`.

## 8.1. HTTP client — odpowiedzialność

HTTP client jest komponentem, który umożliwia aplikacji komunikację z serwerem HTTP.

Typowy przepływ:

```text
Python application
(Business logic)
      |
      |
      ▼
HTTP client
(Request construction and network communication)
      |
      |
      ▼
HTTP API
(Server-side processing)
      |
      |
      ▼
HTTP response
(Status, headers, body)
```

HTTP client zazwyczaj odpowiada za:
1. Konstruowanie requestu.
2. Ustawienie HTTP method, headers i parametrów.
3. Serializację payloadu, jeśli jest wymagany.
4. Wysłanie requestu.
5. Odbiór response.
6. Udostępnienie status code, headers i body aplikacji.

Nie oznacza to, że biblioteka automatycznie rozwiązuje wszystkie problemy. Timeouty, retry, walidacja danych i obsługa błędów nadal wymagają świadomych decyzji.

### 8.2. `urllib` — Python Standard Library

`urllib` to pakiet zawierający kilka modułów związanych z obsługą URL i komunikacją HTTP.

Najważniejsze dla nas:

| Module | Responsibility
|-|-|
| `urllib.request` |	Wysyłanie HTTP requests
| `urllib.parse` | Parsowanie i konstruowanie URL
| `urllib.error` | Obsługa błędów HTTP i URL
| `urllib.response`	| Typy związane z HTTP responses

Na początek interesuje nas `urllib.request`.

### 8.3. Pierwszy HTTP request

Przykład pobrania danych z publicznego API:

```python
from urllib.request import urlopen

url = "https://jsonplaceholder.typicode.com/users/1"

with urlopen(url) as response:
    body = response.read()

print(body)
```

Importujemy funkcję `urlopen`, która otwiera URL i zwraca obiekt odpowiedzi.

**Request**
```python
response = urlopen(url)
```

W uproszczeniu wykonujemy HTTP GET.

Nie przekazaliśmy jawnie metody, więc `urlopen` używa GET dla zwykłego URL HTTP/HTTPS.

**Context manager**
```python
with urlopen(url) as response:
```

To ważny element.

Response jest obiektem zarządzającym zasobem. Context manager zapewnia jego prawidłowe zamknięcie po zakończeniu bloku with, również w przypadku wyjątku.

**Reading response body**
```python
body = response.read()
```

Metoda `read()` odczytuje zawartość response body.

I tutaj pojawia się istotny szczegół: <span style="background-color: #3b82f6; border-radius: 6px;">bytes</span>

`response.read()` zwraca `bytes`, a nie `str`.

Dlaczego?

HTTP przesyła zawartość jako dane bajtowe. Interpretacja tych danych jako tekstu zależy od encodingu.

### 8.4. Bytes → String → Python object

To naturalne połączenie z poprzednim modułem dotyczącym JSON serialization.

Odpowiedź JSON przechodzi następujący proces:

```text
HTTP response body
(bytes)
  |
  |
  ▼
UTF-8 decoding
(str)
  |
  |
  ▼
JSON deserialization
(dict / list / str / int / ...)

Przykładowa implementacja:

```python
import json
from urllib.request import urlopen

url = "https://jsonplaceholder.typicode.com/users/1"

with urlopen(url) as response:
    body = response.read()

    text = body.decode("utf-8")
    data = json.loads(text)

print(data)
```

### 6.5. Co jeszcze udostępnia response?

Obiekt zwrócony przez `urlopen()` zawiera więcej informacji niż samo body.

Przykładowo:

```python
with urlopen(url) as response:
    print(response.status)
    print(response.headers)
    print(response.url)
    print(response.read())
```

| Attribute / Method |	Znaczenie |
|-|-|
| `response.status`	| HTTP status code |
| `response.headers` |Response headers |
| `response.url`	| Final URL |
| `response.read()`	| Odczyt body |

To bezpośrednio odpowiada strukturze HTTP response, którą poznaliśmy wcześniej.

### 6.6. Ważna uwaga: HTTP errors

`urllib.request.urlopen()` ma specyficzne zachowanie.

Dla odpowiedzi HTTP z kodami błędów, np. `404` lub `500`, może zgłosić `HTTPError`, zamiast po prostu zwrócić response z odpowiednim statusem.

`HTTPError` jest jednocześnie wyjątkiem i obiektem podobnym do response.

To zagadnienie rozłożymy dokładniej w części poświęconej error handling.

Na tym etapie wystarczy zapamiętać, że:
- HTTP response nie zawsze oznacza sukces.
- Problemy sieciowe i błędy HTTP to różne kategorie.
- `urllib` wykorzystuje exceptions do sygnalizowania części tych problemów.

## 9. Constructing HTTP Requests

Dotychczas korzystaliśmy z `urlopen(url)`, które automatycznie wykonywało GET z domyślnymi ustawieniami.

Teraz poznamy `urllib.request.Request`.

Pozwala ono jawnie skonstruować HTTP request przed jego wysłaniem.

### 9.1. Request object

```python
from urllib.request import Request, urlopen

url = "https://jsonplaceholder.typicode.com/users/1"

request = Request(
    url,
    headers={
        "Accept": "application/json",
        "User-Agent": "Python HTTP Client"
    },
    method="GET"
)

with urlopen(request) as response:
    body = response.read()
```

Zwróć uwagę na podział odpowiedzialności:

| Element |	Responsibility |
|-|-|
| `Request()` |	Konstruuje HTTP request |
| `headers`	| Definiuje request headers |
| `method` | Określa HTTP method |
| `urlopen(request)` |	Wysyła request |
| `response.read()` | Odczytuje response body |

To ważne: skonstruowanie requestu i jego wysłanie są dwoma osobnymi etapami.

### 9.2. HTTPError

Teraz drugi element.

Załóżmy, że API zwraca:

```HTTP
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "error": "User not found"
}
```

`urlopen()` może zgłosić `HTTPError`.

```python
from urllib.error import HTTPError
from urllib.request import urlopen

try:
    with urlopen("https://jsonplaceholder.typicode.com/users/999999") as response:
        body = response.read()

except HTTPError as error:
    print(error.code)
    print(error.reason)
    print(error.read())
```

HTTPError jest szczególnym przypadkiem wyjątku, który jednocześnie udostępnia informacje o HTTP response.

Możesz odczytać:
- `error.code` — status code,
- `error.reason` — reason phrase,
- `error.headers` — response headers,
- `error.read()` — response body.

Warto zauważyć, że body błędnej odpowiedzi również może zawierać użyteczne informacje, np. JSON z opisem błędu.

### 9.3. HTTPError vs URLError

Nie każdy problem podczas komunikacji z API jest odpowiedzią HTTP z błędnym statusem.

| Exception |	Sytuacja |
|-|-|
| `HTTPError` |	Serwer zwrócił HTTP error response, np. 404 |
| `URLError` |	Problem z dostępem do URL, np. błąd połączenia lub DNS |
| `TimeoutError` |	Operacja przekroczyła limit czasu |
| `JSONDecodeError` |	Body nie zawiera poprawnego JSON |

Uwaga: `HTTPError` dziedziczy po `URLError`, dlatego kolejność obsługi wyjątków ma znaczenie.

## 10. HTTP Client Comparison: `urllib` vs `requests`

Teraz porównamy dwa podejścia do komunikacji HTTP.
- `urllib` — Python Standard Library.
- `requests` — zewnętrzna biblioteka oferująca bardziej ergonomic API.

Najważniejszy cel: zrozumieć, co biblioteka upraszcza, a co nadal pozostaje odpowiedzialnością programisty.

### 10.1. Request construction

W `urllib` poznaliśmy:

```python
from urllib.request import Request, urlopen

request = Request(
    "https://api.example.com/users",
    headers={"Accept": "application/json"},
    method="GET"
)

with urlopen(request) as response:
    body = response.read()
```

W `requests`:

```python
import requests

response = requests.get(
    "https://api.example.com/users",
    headers={"Accept": "application/json"}
)
```

Pamietaj o aktywacji środowiska:
```Bash
source path/to/venv/bin/activate
python3 -m pip install requests
```

Zwróć uwagę na różnicę.

| Operation	| `urllib` |	`requests` |
|-|-|-|
| Construct request |	`Request()`	| `requests.get()` |
| Send request |	`urlopen()`	`requests.get()` |
| Read body |	`response.read()`	| `response.content` |
| Read status |	`response.status`	| `response.status_code` |
| Read headers |	`response.headers` |	`response.headers` |

W `requests` konstrukcja i wysłanie requestu są połączone w jednej operacji.

Nie oznacza to, że biblioteka nie tworzy wewnętrznie obiektu reprezentującego request. Po prostu udostępnia wygodniejszy interfejs.

### 10.2. Query parameters

W poprzednim module poznaliśmy query parameters.

W `urllib` możemy konstruować je przy użyciu `urllib.parse`:

```python
from urllib.parse import urlencode

params = {
    "status": "completed",
    "page": 2
}

query_string = urlencode(params)

url = f"https://api.example.com/transactions?{query_string}"
```

```text
https://api.example.com/transactions?status=completed&page=2
```

W `requests`:
```python
import requests

response = requests.get(
    "https://api.example.com/transactions",
    params={
        "status": "completed",
        "page": 2
    }
)
```

Biblioteka automatycznie konstruuje query string i zajmuje się odpowiednim kodowaniem parametrów.

To dobry przykład abstrakcji, która eliminuje powtarzalną pracę.

### 10.3. JSON serialization

Załóżmy, że chcemy utworzyć użytkownika.

W `urllib`:

```python
import json
from urllib.request import Request, urlopen

payload = {
    "username": "radek",
    "active": True
}

body = json.dumps(payload).encode("utf-8")

request = Request(
    "https://api.example.com/users",
    data=body,
    headers={
        "Content-Type": "application/json",
        "Accept": "application/json"
    },
    method="POST"
)

with urlopen(request) as response:
    result = json.loads(response.read())
```

Musimy samodzielnie:
1. Zserializować Python object do JSON.
2. Zakodować JSON jako bytes.
3. Ustawić `Content-Type`.
4. Przesłać payload.

W `requests`:

```python
import requests

payload = {
    "username": "radek",
    "active": True
}

response = requests.post(
    "https://api.example.com/users",
    json=payload
)

result = response.json()
```

Tutaj:
- `json=payload` automatycznie wykonuje JSON serialization.
- Biblioteka ustawia odpowiedni `Content-Type`.
- `response.json()` wykonuje deserialization response body.
To znacznie mniej kodu.

Ale pamiętaj: `response.json()` może zgłosić wyjątek, jeżeli response body nie zawiera poprawnego JSON.

Biblioteka nie eliminuje konieczności obsługi błędów.

### 10.4. Response processing

Porównajmy odczytywanie danych.

| Operation	| urllib	| requests |
|-|-|-|
| Raw bytes | `response.read()`	| `response.content` |
| Text | `response.read().decode(...)`	| `response.text` |
| JSON | `json.loads(response.read())`	| `response.json()` |
| Status | `response.status`	| `response.status_code` |
| Headers	| `response.headers`	| `response.headers` |

`requests` automatycznie ułatwia interpretację odpowiedzi jako tekstu lub JSON.

Warto jednak pamiętać o różnicy:
- response.content zwraca bytes.
- response.text zwraca str.
- response.json() zwraca Python object.

Podobnie jak wcześniej, JSON root type determinuje typ wyniku.

### 10.5. Error handling

Tutaj pojawia się istotna różnica.

W `urllib` odpowiedzi HTTP z błędnymi statusami są obsługiwane przez wyjątek `HTTPError`.

W `requests`:
```python
response = requests.get(
    "https://api.example.com/users/999"
)

print(response.status_code)
```

Odpowiedź `404` nie powoduje automatycznie wyjątku.

Dostajesz normalny response object.

Możesz jawnie zażądać zgłoszenia wyjątku:

```python
response.raise_for_status()
```

Jeżeli status oznacza HTTP error (`4xx` lub `5xx`), zostanie zgłoszony `requests.HTTPError`.

Przykład:

```python
import requests

try:
    response = requests.get(
        "https://api.example.com/users/999",
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

except requests.HTTPError as error:
    print(f"HTTP error: {error}")

except requests.ConnectionError as error:
    print(f"Connection error: {error}")

except requests.Timeout as error:
    print(f"Timeout: {error}")

except requests.JSONDecodeError as error:
    print(f"Invalid JSON: {error}")
```

Zwróć uwagę na `timeout=10`.

To również istotna różnica: `requests` nie powinno być używane bez świadomego określenia strategii timeoutów w kodzie produkcyjnym.

### 10.6. Co biblioteka faktycznie ukrywa?

Podsumujmy.

| Mechanizm	| `urllib` | `requests` |
|-|-|-|
| HTTP communication |	Tak |	Tak |
| URL encoding |	Jawnie przez `urllib.parse` |	Automatycznie dla `params` |
| JSON serialization |	Jawnie	| `json=` |
| JSON deserialization	| Jawnie |	`.json()` |
| Response processing |	Bardziej manualny |	Bardziej ergonomiczny |
| HTTP error handling |	`HTTPError`	| `raise_for_status()` |
| Timeout |	Obsługiwany	| Obsługiwany |
| External dependency |	Nie |	Tak |

Ważne: `requests` nie jest kolejnym protokołem ani alternatywą dla HTTP.

To biblioteka implementująca HTTP client, podobnie jak `urllib`, ale z innym poziomem abstrakcji.

### 10.7. A gdzie znajduje się `httpx`?

Jeszcze nie będziemy go implementować, ale warto znać jego miejsce.

`HTTPX` to kolejna popularna biblioteka HTTP client dla Pythona.

Oferuje:
- API podobne do requests,
- synchronous i asynchronous requests,
- HTTP/1.1 i HTTP/2,
- bardziej rozbudowane możliwości pracy z nowoczesnymi systemami asynchronicznymi.

Warto zapamiętać:

| Library |	Charakterystyka |
|-|-|
| `urllib` |	Standard Library, bardziej manualne API |
| `requests` |	Ergonomiczne synchronous HTTP client |
| `httpx` |	Sync + async, HTTP/1.1 i HTTP/2 |

### 10.8. Podsumowanie

`urllib` - Więcej jawnych operacji:
```python
body = response.read()
text = body.decode("utf-8")
data = json.loads(text)
```

`requests` - Wygodniejsza abstrakcja:
```python
data = response.json()
```

Application - Nadal Twoja odpowiedzialność:
```python
validator.validate(data)
```

## 11. Response Processing & Validation

Dotychczas zbudowaliśmy przepływ:

```text
HTTP request
    ↓
HTTP response
    ↓
JSON deserialization
    ↓
Manual validation
    ↓
Data processing
```

Teraz rozszerzymy go o ważne rozróżnienie: parsing, schema validation i business validation to trzy różne operacje.

### 11.1. Parsing — czy potrafimy odczytać dane?

Przykład:
```python
data = response.json()
```

Ta operacja próbuje zinterpretować body jako JSON i utworzyć odpowiadający mu obiekt Pythona.

Możliwe rezultaty:

| Response body |	Rezultat |
|-|-|
| `"{""id"": 1}"`	| `dict` |
| `[1, 2, 3]`	| `list` |
| `"""hello"""`	| `str` |
| `42`	| `int` |
| `null`	| `None` |
| Invalid JSON	| JSON decoding exception |

### 11.2. Schema validation — czy dane spełniają kontrakt?

Schema definiuje oczekiwaną strukturę danych.

Przykładowy kontrakt:

```python
USER_SCHEMA = {
    "type": "object",
    "required": ["id", "name", "email"],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "email": {"type": "string"}
    }
}
```

Walidacja przez jsonschema:

```python
from jsonschema import validate

validate(instance=data, schema=USER_SCHEMA)
```

Biblioteka sprawdza m.in.:
- czy wymagane pola istnieją,
- czy pola mają odpowiednie typy,
- czy struktura jest zgodna ze schematem.

Możesz również definiować nested objects, arrays, ograniczenia wartości i wiele innych reguł.

**Istotne:** `validate()` zgłasza `ValidationError`, jeśli dane nie spełniają schematu.

### 11.3. Business validation — czy dane mają sens biznesowy?
Schema nie musi obejmować wszystkich reguł aplikacji.

Załóżmy, że otrzymujesz:

```JSON
{
  "id": 15,
  "name": "John",
  "email": "john@example.com",
  "balance": -500
}
```

Schema może zaakceptować tę strukturę.

Jednak aplikacja bankowa prawdopodobnie nie zaakceptuje ujemnego salda w określonym kontekście biznesowym.

Przykładowa reguła:

```python
if data["balance"] < 0:
    raise ValueError("Balance cannot be negative")
```

To business validation.

Nie jest to już kontrola formatu ani struktury. To kontrola znaczenia danych w kontekście aplikacji.

### 11.4. Cały proces

```
1.  HTTP Response
    Status, headers, body
        |
        ▼
2.  JSON Parsing
    Czy body jest poprawnym JSON?
        |
        ▼
3.  Schema Validation
    Czy struktura odpowiada kontraktowi?
        |
        ▼
4.  Business Validation
    Czy dane spełniają reguły aplikacji?
        |
        ▼
5.  Application Processing
```

Każdy etap odpowiada na inne pytanie. Nie należy traktować ich jako zamienników.