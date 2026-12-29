# Module 08.3 — File Handling

## EXERCISE 126 — File lifecycle
with open("sample.txt", "w", encoding="utf-8") as file:
    print(file.closed)
    file.write("Hello Python")

print(file.closed)

# predict:
# 1. Co zwróci file.closed wewnątrz bloku?
# closed jest atrybutem obiektu pliku, a nie metodą. Dlatego nie znajdziesz go jako closed().
# zwracan boolean
# wewnatrz bloku zwroci false. poniewaz close pliku nastepuja po zakonczeniu boku with

# 2. Co zwróci po opuszczeniu bloku?
# boolean true

# 3. Czy zmienna file nadal istnieje po zakończeniu with?
# Python nie tworzy osobnego scope dla instrukcji with. Zmienna przypisana w bloku pozostaje dostępna po jego zakończeniu.
print(type(file))   # <class '_io.TextIOWrapper'>
# Masz nadal referencję do obiektu pliku, ale zasób jest zamknięty.

# 4. Czy istnienie zmiennej file oznacza, że plik pozostaje otwarty?
# nie

