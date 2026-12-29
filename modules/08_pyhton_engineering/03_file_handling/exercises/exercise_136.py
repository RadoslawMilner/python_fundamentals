# Module 08.3 — File Handling

## EXERCISE 136 — writelines()
lines = ["Python", "Ruby", "Java"]

with open("sample.txt", "w", encoding="utf-8") as file:
    result = file.writelines(lines)

    print(result)
    print(file.tell())

with open("sample.txt", "r", encoding="utf-8") as file:
    print(repr(file.read()))

# 1. Co zwróci writelines()?
# writelines() nie zwraca liczby zapisanych znaków ani bajtów. - None

# 2. Jaka będzie pozycja strumienia po zapisie?
# 14
# writelines() nie dodaje automatycznie separatorów linii. Zapisuje kolejne elementy iterable dokładnie w takiej postaci, w jakiej zostały przekazane.

# 3. Jak będzie wyglądała zawartość pliku?
# PythonRubyJava

