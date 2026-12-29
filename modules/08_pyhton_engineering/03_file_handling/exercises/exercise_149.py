# Module 08.3 — File Handling

## EXERCISE 149 — Encoding errors
text = 'Python ą'

print(text.encode('ascii', errors='ignore'))
print(text.encode('ascii', errors='replace'))

try:
    print(text.encode('ascii'))
except UnicodeEncodeError as error:
    print(type(error).__name__)

# b'Python'
# b'Python ?'
# UnicodeEncodeError

print(text.encode('ascii', errors='ignore')) # b'Python'
# Pomijamy 'ą'. Niemozemy tego znaku zakodować, poniewaz znajduje się on poza zakresem ASCII. Więc ignorujemy error, jednoczesnie pomijając ten znak w trakcie konwersji.
print(text.encode('ascii', errors='replace')) # b'Python ?'
# Zastępujemy 'ą' znakiem: '?'. Niemozemy tego znaku zakodować, poniewaz znajduje się on poza zakresem ASCII. Więc zamieniamy ten znak na znak zastępczy w trakcie konwersji.
# w kodowaniu ASCII jest to bajt 0x3F

# blok: try/except:
# 1. encode('ascii') próbuje zakodować tekst.
# 2. Nie może zakodować ą.
# 3. Zostaje zgłoszony UnicodeEncodeError.
# 4. except przechwytuje wyjątek.
# 5. type(error).__name__ zwraca nazwę jego klasy jako str.

# type(error) -> <class 'UnicodeEncodeError'>
# type(error).__name__ -> 'UnicodeEncodeError'

