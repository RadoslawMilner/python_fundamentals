# Module 08.3 — File Handling

## EXERCISE 137 — write() vs writelines() + newline handling
lines = ['Python', 'Ruby', 'Java']

with open('sample.txt', 'w',  encoding='utf-8') as file:
    file.write('\n'.join(lines))

with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read()))
    len(repr(file.read()))

# predicted:
# 1. Jaka będzie zawartość pliku?
# Python\nRuby\nJava

# 2. Czy ostatni element (Java) będzie zakończony znakiem \n?
# nie

# 3. Ile wyniesie len() zapisanego tekstu?
# 16

