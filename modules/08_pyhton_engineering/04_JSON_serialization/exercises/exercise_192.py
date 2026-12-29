# Module 08.4 — JSON & Serialization

## EXERCISE 192 — Exception Propagation & Responsibility

# Tym razem skupimy się na decyzji architektonicznej: gdzie powinien być obsługiwany wyjątek?

# Scenario
# Budujemy dwie funkcje:
# - load_json() — odpowiada wyłącznie za odczyt i deserializację JSON.
# - process_transactions() — wykorzystuje odczytane dane i wykonuje dalsze przetwarzanie.

import json
from pathlib import Path

def load_json(source):
    with open(source, 'r', encoding='utf-8') as file:
        return json.load(file)

def process_transactions(source):
    try:
        data = load_json(source)
    except FileNotFoundError:
        print('Source file not found')
        return []
    except json.JSONDecodeError:
        print('Source contains invalid JSON')
        return []

    valid_currencies = {'EUR', 'USD', 'PLN'}
    result = []

    for transaction in data['transactions']:
        if not isinstance(transaction['id'], int):
            continue
        if not isinstance(transaction['amount'], (int, float)):
            continue
        if transaction['currency'] not in valid_currencies:
            continue

        result.append(transaction)

    return result

# EXERCISE 192.1 - Prediction

# Załóżmy trzy sytuacje:
# - A: plik nie istnieje.
# - B: plik zawiera niepoprawny JSON.
# - C: JSON jest poprawny, ale rekord nie zawiera klucza currency.

# Dla każdej sytuacji określ:
# 1. Czy wyjątek zostanie obsłużony?
# - A: Tak, przez handler: except FileNotFoundError
# - B: Tak, przez handler: except json.JSONDecodeError:
# - C: Nie ma obsługi dla wyjątku: KeyError

# 2. Czy zostanie przechwycony przez process_transactions()?
# - A: Tak
# - B: Tak
# - C: Nie

# 3. Co zwróci funkcja lub jaki wyjątek opuści funkcję?
# - A: []
# - B: []
# - C: KeyError

# EXERCISE 192.2 - Architecture

# 1. Dlaczego load_json() nie obsługuje wyjątków samodzielnie?
# funkcja ta ma odczytać i zdeserializować JSON. Nie musi decydować, co aplikacja zrobi z błędem. load_json() nie musi znać szczegółów.

# 2. Dlaczego process_transactions() obsługuje FileNotFoundError i JSONDecodeError?
# Kontrakt tej funkcji zakłada, że brak pliku lub niepoprawny JSON oznacza brak możliwości przetworzenia transakcji, a jej odpowiedzią w takich sytuacjach jest pusta lista.

# 3. Czy Twoim zdaniem KeyError z przypadku C powinien być obsłużony w process_transactions()? Uzasadnij decyzję.
# ponownie. uwazam ze funkcja process_transactions powinna wywolywac funkcje odpowiadajace za walidacje. wsrod tych funkcji walidujacych dane, powinna znalezc sie taka,
# ktora bedzie naturalnie obslugiwac (nie)poprawne waluty

