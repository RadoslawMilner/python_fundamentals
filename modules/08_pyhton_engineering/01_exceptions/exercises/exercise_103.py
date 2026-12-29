# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 103 — Kolejność except i hierarchia dziedziczenia
try:
    raise InsufficientFundsError('Insufficient funds')

except FinancialError:
    print('Financial error')

except InsufficientFundsError:
    print('Insufficient funds')

# Pierwszy pasujący blok except wygrywa.
# Python zgłasza InsufficientFundsError.
# Sprawdza pierwszy except.
# InsufficientFundsError jest podklasą FinancialError.
# Dopasowanie jest prawidłowe. Wykonuje pierwszy blok. Pomija wszystkie pozostałe bloki except.
# Output: Financial error

# Od najbardziej szczegółowego wyjątku do najbardziej ogólnego. Wiec powinny zostac ZAMIENIONE.
# - InsufficientFundsError obsługuje konkretny przypadek.
# - FinancialError obsługuje pozostałe błędy finansowe, które nie zostały wcześniej przechwycone.
# Możesz myśleć o tym jak o dopasowywaniu wzorców: najpierw szczegółowe warunki, na końcu ogólny fallback.

