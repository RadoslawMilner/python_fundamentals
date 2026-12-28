# Module 04.2 - Functions — Parameters, Arguments & Scope

### Cele:
- parametry i argumenty,

## 1. Parameters vs arguments

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Alex")
```

- name — parameter (parametr funkcji).
- "Alex" — argument przekazany podczas wywołania.

## 2. Multiple parameters

```python
def calculate_total(price, quantity):
    total = price * quantity
    print(total)

calculate_total(25, 4)
```

Funkcja może przyjmować wiele argumentów.
