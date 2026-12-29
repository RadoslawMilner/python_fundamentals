# Module 08.3 — File Handling

## EXERCISE 172 — Path.relative_to() vs Path.parents

from pathlib import Path

path = Path('/home/user/project/data/archive/users.csv')

# 1. Jakie wartości zostaną wypisane?
print(path.parent)      # /home/user/project/data/archive
print(path.parents[0])  # /home/user/project/data/archive
print(path.parents[2])  # /home/user/project
print(path.parents[-1]) # /

print(path.parent == path.parents[0])                # True
print(path.parents[2] == Path('/home/user/project')) # True
print(len(path.parents))                             # 6

# 2. Dlaczego parents[0] odpowiada parent?
# .parent zwraca bezpośredniego rodzica, a .parents[0] jest pierwszym elementem sekwencji wszystkich rodziców.

# 3. Czy parents sprawdza istnienie katalogów w filesystemie?
# Nie. To operacja na reprezentacji ścieżki.

# 4. Co się stanie, jeśli spróbujemy odczytać path.parents[10]?
# Indeks poza zakresem - Zgłosi IndexError.

# 5. Czy parents można iterować i wykorzystać np. do znalezienia konkretnego katalogu nadrzędnego?
# parents jest sekwencją, a nie iteratorem ani generatorem. WIEC: next(path.parents) -> error
# for parent in path.parents:    print(parent) -> works, ponieważ sekwencja jest iterowalna.

