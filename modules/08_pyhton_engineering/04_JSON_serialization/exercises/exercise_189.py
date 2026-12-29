# Module 08.4 — JSON & Serialization

## EXERCISE 189 - JSON Error Handling - Prediction

import json
from pathlib import Path

# A
json.loads('{"name": "Radek",}')

# B
json.dumps({'tags': {'python', 'ruby'}})

# C
with open('missing.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# D
json.loads('{"age": "thirty"}')

# EXERCISE 189.1 - Identify exceptions

# Dla każdego przypadku określ:
# 1. Czy operacja zakończy się sukcesem?
# A — fail - Trailing comma
# B - fail - set
# C - fail - missing file
# D - success

# 2. Jeśli nie, jaki wyjątek zostanie zgłoszony?
# A - json.decoder.JSONDecodeError
# B - TypeError
# C - FileNotFoundError

# 3. Na jakim etapie występuje problem?
# A - parsing / syntax validation
# B - serialization
# C - wystąpi podczas próby otwarcia pliku, zanim json.load() zostanie wywołane.
#     1. Python wykonuje open().
#     2. System operacyjny próbuje odnaleźć plik.
#     3. Plik nie istnieje.
#     4. open() zgłasza FileNotFoundError.
#     5. Blok with nie zostaje rozpoczęty.

# EXERCISE 189.2 - Distinguish error categories

# Dla przypadku: D:
# 1. Dlaczego parser nie zgłasza błędu?
# poniewaz wszystko jest zgodne. budowa obiektu. syntax.

# 2. Kto powinien sprawdzić, czy age jest liczbą?
# czlowiek, ktory zaimplementuje funkcje, obslugujaca taki przypadek mapowania oraz potencjalny handler

# 3. Dlaczego walidacja danych powinna być oddzielona od parsowania JSON?
# Rozdzielenie oznacza przede wszystkim odpowiedzialność:
# - Parser odpowiada za poprawność składni JSON.
# - Walidator kontraktu odpowiada za strukturę i typy.
# - Logika biznesowa odpowiada za reguły domenowe.
# Nie muszą to być trzy osobne moduły ani trzy osobne funkcje. To rozdzielenie logicznych odpowiedzialności.

