# Module 08.3 — File Handling

## EXERCISE 142 — write() and file cursor positioning
with open('sample.txt', 'w', encoding='utf-8') as file:
    file.write("Python")
    file.seek(0)
    file.write("Ruby")

with open('sample.txt', 'r', encoding='utf-8') as file:
    print(repr(file.read()))

# predict:
# - Końcowa zawartość: 'Rubyon'.
# - seek(0) nie usuwa zawartości. Przesuwa kursor.
# - Krótszy zapis nadpisuje tylko odpowiednią część istniejącej zawartości. Pozostałe dane zostają.

# seek() — określa, gdzie nastąpi następny odczyt lub zapis.
# write() — zapisuje od aktualnej pozycji, zastępując istniejące dane w tym zakresie.
# tryb: w — obcina plik przy otwarciu.
# tryb: r+ — pozwala zapisywać bez początkowego obcinania pliku.

