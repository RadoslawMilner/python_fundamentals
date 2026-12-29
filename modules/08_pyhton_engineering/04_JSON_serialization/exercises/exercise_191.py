# Module 08.4 — JSON & Serialization

## EXERCISE 191 — JSON Error Handling in Practice
# - missing.json nie istnieje.
# - invalid.json zawiera {"transactions": [}.
# - valid.json zawiera poprawny JSON.

import json
from pathlib import Path

def load_transactions(source):
    try:
        with open(source, 'r', encoding='utf-8') as file:
            data = json.load(file)

    except FileNotFoundError:
        print('File not found')

    except json.JSONDecodeError:
        print('Invalid JSON')

    else:
        print('JSON loaded successfully')
        return data

    finally:
        print('Loading finished')


# A
load_transactions(Path('missing.json'))

# B
load_transactions(Path('invalid.json'))

# C
load_transactions(Path('valid.json'))

# EXERCISE 191.1 - Exception analysis — Prediction

# Dla każdego przypadku określ:
# 1. Który blok zostanie wykonany?
# A: try, except FileNotFoundError, finally
# B: try, except json.JSONDecodeError, finally
# C: try, else, finally

# 2. Jaki będzie output?
# A: File not found
# A: Loading finished

# B: Invalid JSON
# B: Loading finished

# C: JSON loaded successfully
# C: Loading finished

# 3. Czy funkcja zwróci wartość? Jeśli tak, jaką?
# A: Tak. None
# B: Tak. None
# C: Tak. data

# 4. Czy finally wykona się we wszystkich przypadkach?
# Tak

# EXERCISE 191.2 - Exception hierarchy — Prediction

# 1. Dlaczego FileNotFoundError i JSONDecodeError mogą być obsługiwane przez osobne except?
# - FileNotFoundError — problem z dostępem do pliku.
# - JSONDecodeError — problem z parsowaniem zawartości. Oznacza niepoprawną składnię JSON, a niekoniecznie niepoprawną wartość biznesową.

# 2. Czy JSONDecodeError jest podklasą ValueError?
# tak. poniewaz taki wyjatek objawia sie wtedy gdy sam json jest niepoprawnie skonstruowany. np. ma niewlasiciwe nawiasy. wiec cala wartosc tego jsona, jest nieprawidlowa.

# 3. Co się stanie, jeżeli dodamy na początku:
    # except Exception:
        # print('Something went wrong')
    # a dopiero później except FileNotFoundError i except json.JSONDecodeError?

# output: Something went wrong.
# Pierwszy handler przechwyci oba wyjątki, ponieważ oba dziedziczą po Exception.
# Późniejsze handlery nie zostaną osiągnięte.

# !!! IMPORTANT:
# Kolejność handlerów except ma znaczenie.
# Najpierw bardziej szczegółowe wyjątki, później bardziej ogólne.

