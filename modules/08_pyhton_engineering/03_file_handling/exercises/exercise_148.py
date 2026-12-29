# Module 08.3 — File Handling

## EXERCISE 148 — Encoding and Decoding
text = 'ą€'
encoded = text.encode('utf-8')
decoded = encoded.decode('utf-8')

print(len(text))
print(len(encoded))
print(len(decoded))

print(encoded == text)
print(decoded == text)

# 1. Jakie wartości zwrócą trzy wywołania len()?
# 2
# 5
# 2

# 2. Co zwróci encoded == text? Dlaczego?
# False. Poniewaz te zmienne maja inne typy. encodeed to klasa bytes. text to klasa str. 

# 3. Co zwróci decoded == text? Dlaczego?
# True. Poniewaz. decoded to przywrocony pierwrotny text

# 4. Czy encode() i decode() modyfikują oryginalny obiekt, czy tworzą nowy?
# str i bytes są typami immutable.
# encode() i decode() nie modyfikują obiektów wejściowych — zwracają obiekty wynikowe.

