# Module 08.3 — File Handling

## EXERCISE 150 — Decoding errors
data = b'Python \xff'

print(data.decode('utf-8', errors='ignore'))
print(data.decode('utf-8', errors='replace'))

try:
    print(data.decode('utf-8'))
except UnicodeDecodeError as error:
    print(type(error).__name__)

# predicted output:
# Python
# Python �
# UnicodeDecodeError

# Różnica między encoding i decoding:
# | Operacja                  | errors='replace' | Zastępczy znak
# | Encoding (str → bytes)	  | Bajt zastępczy	 | ? (0x3F w ASCII)
# | Decoding (bytes → str)	  | Znak zastępczy   | � (U+FFFD)

# Różnica:
# - podczas encoding wynik musi być reprezentowalny w docelowym kodowaniu, tutaj ASCII.
# - podczas decoding Python tworzy obiekt str, więc może użyć Unicode Replacement Character.

