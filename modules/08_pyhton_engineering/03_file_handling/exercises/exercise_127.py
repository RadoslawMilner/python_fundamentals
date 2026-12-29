# Module 08.3 — File Handling

## EXERCISE 127 — File modes
open("sample.txt", "r")
# operacja sie powiedzie poniewaz plik juz istnieje.

open("sample.txt", "w")
# operacja sie powiedzie. plik zostanie nadpisany poniewaz juz istnieje.

open("sample.txt", "a")
# operacja sie powiedzie. zostanie dopisane ządanie do pliku, poniewaz juz istnieje.

open("sample.txt", "x")
# operacja sie nie powiedzie. powinien pojawic sie wyjatek, jesli bedzie to w bloku with

# IMPORTANT !!! FileExistsError nie wynika z użycia with. Wystąpi już podczas wywołania open().

