# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 98 — Multiple exceptions
def safe_convert(value):
    try:
        converted = int(value)
    except (ValueError, TypeError):
        return None
    else:
        return converted

safe_convert('123')
# 123
safe_convert('abc')
safe_convert(None)
safe_convert(12.8)
# 12

# TypeError — operacja nie jest obsługiwana dla danego typu obiektu.
# ValueError — typ argumentu jest akceptowalny, ale jego wartość jest nieprawidłowa dla danej operacji.
# Przykładowo int("999999999999999999") działa poprawnie.

