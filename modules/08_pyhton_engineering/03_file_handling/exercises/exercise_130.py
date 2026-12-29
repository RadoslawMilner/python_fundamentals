# Module 08.3 — File Handling

## EXERCISE 130 — Iterating over files
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line)

# Cały plik ładowany przed iteracją?	Nie
# Kursor przesuwa się podczas iteracji?	Tak
# Kursor po zakończeniu pętli?	EOF
# Druga pętla odczyta dane ponownie?	Nie
# Jak rozpocząć ponownie?	file.seek(0)

