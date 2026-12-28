# Module 05.1 — Collections: Lists

## 1. List — teoria

Listy już znasz, ale teraz spojrzymy na nie bardziej systematycznie.

#### Creating and accessing

```python
numbers = [10, 20, 30, 40, 50]
numbers[0]    # 10
numbers[-1]   # 50
numbers[1:4]  # [20, 30, 40]
```

#### Ważne:
- Indeksy zaczynają się od 0.
- Indeksy ujemne liczą od końca.
- Slicing nie uwzględnia górnej granicy.

#### Modifying - Najważniejsze operacje:

| Operation |	Purpose |
| - | - |
| append(x) |	Dodaje jeden element na końcu |
| extend(iterable) |	Dodaje elementy z iterowalnego obiektu |
| insert(i, x) | Wstawia element pod indeksem |
| remove(x) |	Usuwa pierwsze wystąpienie wartości |
| pop(i) | Usuwa i zwraca element |
| clear() | Usuwa wszystkie elementy |
| copy() | Tworzy shallow copy |

Szczególnie zwróć uwagę na różnicę:

```python
numbers.append([60, 70])
```

#### vs

```python
numbers.extend([60, 70])
```

Pierwsza operacja dodaje jeden element będący listą. Druga dodaje dwa osobne elementy.

## 2. List Methods

Metody takie jak:
- append()
- extend()
- insert()
- remove()
- sort()
- reverse()

modyfikują istniejącą listę i zazwyczaj zwracają None.

#### Natomiast:
- sorted()
- reversed()

zwracają nowe iteratory lub kolekcje zależnie od operacji.

**To ważne rozróżnienie, szczególnie gdy zaczniesz łączyć metody.**