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