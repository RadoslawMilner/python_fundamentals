# Module 08.3 — File Handling

## EXERCISE 171 — Path.is_relative_to() and Path.relative_to()

from pathlib import Path

base = Path('/home/user/project')
path = Path('/home/user/project/data/users.csv')
other = Path('/home/user/archive/users.csv')

# 1. Jakie wartości zostaną wypisane?
print(path.is_relative_to(base))  # True
print(other.is_relative_to(base)) # False

print(path.relative_to(base))     # data/users.csv

try:
    print(other.relative_to(base))
except ValueError:
    print('Path is outside base') # Path is outside base

# 2. Czy is_relative_to() wykonuje rekurencyjne sprawdzanie filesystemu?
# is_relative_to() nie wykonuje operacji filesystemowych.

# 3. Czy relative_to() modyfikuje oryginalną ścieżkę?
# relative_to() zwraca nowy obiekt Path. Oryginalny pozostaje bez zmian.

# 4. Czy is_relative_to() i relative_to() automatycznie rozwiązują .. oraz symlinki? ORAZ 5. Dlaczego relative_to() zgłasza ValueError, zamiast zwracać ścieżkę z ../?

# Obie metody operują na składni ścieżek. Nie wykonują automatycznie resolve().
# Nawet jeśli po rozwiązaniu .. ścieżka prowadzi gdzie indziej, metoda nie wykonuje takiej analizy.

# relative_to() nie jest metodą obliczającą dowolną relatywną ścieżkę między dwoma punktami.
# Jeśli warunek nie jest spełniony, zgłasza ValueError.

