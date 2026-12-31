# Module 08.5 — HTTP & APIs

## EXERCISE 209 — HTTP Methods & Status Codes

# 1. Chcesz zmienić wyłącznie pole `active` użytkownika, pozostawiając pozostałe pola bez zmian. Która metoda jest najbardziej odpowiednia?
# PATCH jest przeznaczony do częściowej modyfikacji reprezentacji zasobu.

# 2. DELETE zwrócił 204 za pierwszym razem, a 404 za drugim. Czy metoda nadal może być idempotent?
# Tak, ponieważ zamierzony efekt na stan serwera jest taki sam
# Idempotency dotyczy efektu na stan serwera, nie identyczności odpowiedzi.

# 3. Które stwierdzenie jest poprawne?
# GET jest safe i idempotent. Safe i idempotent to odrębne właściwości.