# Module 08.3 — File Handling

## EXERCISE 133 — strip(), rstrip() i splitlines()
line = "  Python\n"

print(repr(line.strip()))
print(repr(line.rstrip()))
print(line.splitlines())

# '\n' is a whitespace

# 'Python'
# '  Python'
# ['  Python']

# jaka jest różnica między strip() i rstrip()?
# strip usuwa z przodu i na koncu stringa whitespace.
# rstrip usuwa na koncu stringa whitespace.

