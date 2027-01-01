# Module 08.5 — HTTP & APIs

## EXERCISE 212 — REST API Architecture

# 1. Czym jest resource w REST?
# Konceptem identyfikowanym przez URI

# 2. Jaka jest różnica między resource a representation?
# Resource to zasób, representation to jego konkretna reprezentacja
# Ten sam resource może mieć różne representations, np. JSON i XML.
# Nie musi odpowiadać tabeli ani rekordowi bazy danych.

# 3. Czy Rails `resources :users` automatycznie gwarantuje RESTful API?
# Nie, ponieważ semantyka i implementacja również muszą być poprawne
# Routing wspiera REST conventions, ale nie gwarantuje spełnienia REST constraints.

# 4. Które stwierdzenie dotyczące REST i RPC jest prawdziwe?
# Oba style mogą współistnieć w jednym API
# REST i RPC są różnymi podejściami i mogą być łączone zależnie od charakteru operacji.
