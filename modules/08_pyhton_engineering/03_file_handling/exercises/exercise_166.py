# Module 08.3 — File Handling

## EXERCISE 166 — Path.read_bytes() and Path.write_bytes()

from pathlib import Path

path = Path('data/sample.bin')

result = path.write_bytes('ą€'.encode('utf-8'))

data = path.read_bytes()

# 1. Jakie wartości zostaną wypisane?
print(result)                              # 5
print(data)                                # b'\xc4\x85\xe2\x82\xac'
print(len(data))                           # 5
print(len(data.decode('utf-8')))           # 2
print(type(data).__name__)                 # atrybut __name__ z obiektu reprezentującego typ: bytes
print(type(data.decode('utf-8')).__name__) # atrybut __name__ z obiektu reprezentującego typ: str

# 2. Dlaczego result jest równy len(data)?
# - write_bytes() zwraca liczbę zapisanych bajtów.
# - read_bytes() zwraca bytes.
# - len(bytes) zwraca liczbę bajtów.

# 3. Czy write_bytes() zastępuje istniejącą zawartość pliku?
# tak

# 4. Czy read_bytes() wykonuje jakiekolwiek automatyczne dekodowanie?
# nie

# 5. Jaka jest zasadnicza różnica między read_bytes() a read_text() na poziomie operacji I/O?
# - read_bytes() zwraca bajty bez dekodowania.
# - read_text() odczytuje bajty i dekoduje je zgodnie z podanym encodingiem.

