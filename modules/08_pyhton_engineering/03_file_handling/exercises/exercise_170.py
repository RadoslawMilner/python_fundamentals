# Module 08.3 — File Handling

## EXERCISE 170 — Path.with_suffix() and Path.with_name()

from pathlib import Path

path = Path('data/archive/users.csv')

suffix_path = path.with_suffix('.json')
name_path = path.with_name('orders.csv')
stem_path = path.with_stem('customers')

# 1. Jakie wartości zostaną wypisane?
print(path)                               # PosixPath('data/archive/users.csv')
print(suffix_path)                        # PosixPath('data/archive/users.json')
print(name_path)                          # PosixPath('data/archive/orders.csv')
print(stem_path)                          # PosixPath('data/archive/customers.csv')

print(path.exists())                      # False
print(path == suffix_path)                # False
print(path.parent == suffix_path.parent)  # True

# 2. Czy with_suffix() i with_name() modyfikują oryginalny obiekt?
# nie. 'tylko' zwracaja nowy

# 3. Czy with_suffix('.json') zmienia również katalog nadrzędny?
# nie.

# 4. Jaka jest różnica między with_name() a with_stem()?
# with name moze zmienic rozszerzenie

# 5. Czy te metody wymagają, aby wskazywany plik istniał?
# nie

# IMPORTANT ! 
# with_suffix() nie jest metodą do dowolnego przetwarzania rozszerzeń złożonych.
# archive.tar.gz
# -> suffix: .gz,
# -> stem: archive.tar.

