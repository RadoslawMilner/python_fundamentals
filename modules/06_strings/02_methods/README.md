# Module 06.2 — Strings: String Methods

Dotychczas poznaliśmy podstawowe operacje na stringach. Teraz rozszerzymy je o metody wykorzystywane przy czyszczeniu, walidacji i parsowaniu danych.

## 1. Whitespace — `strip()`, `lstrip()`, `rstrip()`

Whitespace to m.in. spacje, tabulatory i znaki nowej linii.

```python
text = "   Python Developer   "
text.strip()   # "Python Developer"
text.lstrip()  # "Python Developer   "
text.rstrip()  # "   Python Developer"
```

Możesz też przekazać zbiór znaków do usunięcia:

```python
text = "###Python###"
text.strip("#")  # "Python"
```

**Uwaga: `strip("#")` usuwa wskazane znaki z obu końców, a nie konkretny podciąg znaków.**

przykład:

```python
value = "www.example.com"

print(value.strip("w.com")) # example
print(value.lstrip("w")) # .example.com
print(value.rstrip(".com")) # www.example
```

### Mechanizm:

Kluczowa subtelność: argument chars nie jest traktowany jako fragment tekstu. Jest zbiorem znaków, które Python usuwa kolejno z odpowiedniej strony, dopóki napotyka znaki należące do tego zbioru.

1. `strip("w.com")` — usuwa z obu stron znaki w, ., c, o, m. Rezultat: example.
2. `lstrip("w")` — usuwa początkowe znaki w. Rezultat: .example.com.
3. `rstrip(".com")` — usuwa końcowe znaki należące do zbioru ., c, o, m. Rezultat: www.example.

### Ważne rozróżnienie: `removeprefix()`, `removesuffix()`

```python
"www.example.com".strip("w.com")  # "example"
"www.example.com".removeprefix("www").removesuffix(".com")  # "example"
```

Oba przykłady dają ten sam wynik, ale działają na zupełnie innych zasadach. `removeprefix()` i `removesuffix()` usuwają konkretne fragmenty tekstu.


## 2. `startswith()`, `endswith()`

Przydatne przy walidacji i klasyfikacji tekstu.

```python
filename = "report.csv"
filename.startswith("report")  # True
filename.endswith(".csv")     # True
```

Obie metody zwracają `Boolean`.

## 3. Searching — `find()` i `index()`

Obie metody szukają podciągu.

```python
text = "Python Programming"
text.find("Pro")   # 7
text.index("Pro")  # 7
```

#### Różnica:

| Metoda | Gdy nie znajdzie tekstu |
| - | - |
| find() | Zwraca -1 |
| index() | Rzuca ValueError |

Do bezpiecznego wyszukiwania często wygodniejszy jest `find()`.

## 4. Replacing — `replace()`

```python
text = "I like Ruby"
text.replace("Ruby", "Python")
# "I like Python"
```

Możesz ograniczyć liczbę zamian:

```python
text = "apple apple apple"
text.replace("apple", "orange", 1)
# "orange apple apple"
```

## 5. Splitting & Joining

Poznaliśmy już oba mechanizmy, ale teraz uporządkujmy ich relację.

split() dzieli string na listę:

```python
record = "Alex;32;Warsaw"
record.split(";")
# ["Alex", "32", "Warsaw"]
```

join() łączy iterable stringów w jeden string:
```python
parts = ["Alex", "32", "Warsaw"]
" | ".join(parts)
# "Alex | 32 | Warsaw"
```

**Ważne: join() jest metodą separatora, a nie listy.**

## 6. Czym jest `repr()`?

`repr()` to wbudowana funkcja Pythona, która zwraca tekstową reprezentację obiektu przeznaczoną przede wszystkim do diagnostyki i debugowania.

Porównaj:

```python
value = "Python\n"

print(value)
print(repr(value))
```

Output:
```python
Python

'Python\n'
```

### Różnica:
- `print()` wyświetla zawartość stringa.
- `repr()` pokazuje jego reprezentację, w tym znaki specjalne, które normalnie nie są widoczne.

### Przykłady:

| Wartość	| `print()` | `repr()` |
|-|-|-|
| `"Python"` | `Python` | `'Python'` |
| `"Python\n"` | Python + nowa linia | `'Python\n'` |
| `"\n"` |	pusta linia	| `'\n'` |
| `""` |	nic |	'' |
| `"Python\tRuby"` | Python + tabulator + Ruby | `'Python\tRuby'` |

## 7. `splitlines()`

Input:

```python
'  Python'
```

```python
print(line.splitlines()) # ['  Python']
```

`splitlines()` rozpoznaje znaki końca linii i usuwa je z wynikowych elementów. 

**Pamiętaj, ze NIE usuwa początkowych i koncowych spacji!**

## 8. `isspace()`

`str.isspace()` sprawdza, czy wszystkie znaki w stringu są whitespace.

```python
print("\n".isspace())  # True
print(" ".isspace())   # True
print("\t".isspace())  # True
print("".isspace())    # False
```