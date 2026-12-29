# Module 08.1 — Wyjątki (Exceptions)

## EXERCISE 97 — try, except, else, finally
def safe_convert(value):
    try:
        converted = int(value)
    except ValueError:
        return None
    else:
        return converted
    finally:
        print("Conversion attempted")

safe_convert('123')
# Conversion attempted
# 123
safe_convert('abc')
# Conversion attempted
safe_convert('-15')
# Conversion attempted
# -15

# pytanie kontrolne: tak. finally wykona sie równiez gdy 'try' zakonczy sie przez return.
# oczywiscie wtedy 'else' nie ma sensu, ale generalnie, to tak. taka jest idea/cel finally. Bezwzgledu na wynik.

# ponadto:
# Zobaczysz Cleanup, a następnie Python przekaże dalej ZeroDivisionError.
# IMPORTANT:
# finally nie oznacza więc obsługi błędu. Służy przede wszystkim do wykonywania operacji kończących, np. zwalniania zasobów.

