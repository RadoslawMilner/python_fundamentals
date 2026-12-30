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