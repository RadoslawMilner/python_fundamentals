# Module 08.3 — File Handling

## EXERCISE 169 - Path.open() with append mode

# - data/log.txt istnieje.
# - Początkowa zawartość: START\n.
# - Kod wykonuje się w katalogu project.

from pathlib import Path

path = Path('data/log.txt')

with path.open('a', encoding='utf-8') as file:
# 1. Jakie wartości zostaną wypisane?
    print(file.tell())      # 6
    file.write('Python\n')
    print(file.tell())      # 13
    file.seek(0)
    file.write('Ruby\n')
    print(file.tell())      # 18

print(repr(path.read_text(encoding='utf-8'))) # START\nPython\nRuby\n

# 2. Dlaczego seek(0) nie powoduje nadpisania początku pliku w trybie a?
# Append mode wymusza zapis na końcu pliku niezależnie od aktualnej pozycji ustawionej przez seek().
# - seek() zmienia pozycję strumienia;
# - append mode określa miejsce wykonywania zapisów.

# 3. Czy tell() zwraca pozycję kursora, czy rozmiar pliku?
# Zwraca aktualną pozycję strumienia (kursora), a nie rozmiar pliku jako osobną właściwość.

# 4. Czy Path.open('a') zachowuje się inaczej niż open(path, 'a')?
# Wybór API nie zmienia semantyki append mode.

