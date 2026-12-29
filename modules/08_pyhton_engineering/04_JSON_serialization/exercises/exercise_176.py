# Module 08.4 — JSON & Serialization

## EXERCISE 176 — JSON Fundamentals - predict:

# 1. Czy poniższy zapis jest poprawnym JSON?
{
    "name": "Alice",
    "age": 30,
    "active": True
}
# Nie, poniewaz Boolean jest zapisany niepoprawnie. Powinno byc: true

# 2. Czy poniższy zapis jest poprawnym Pythonem?
{
    "name": "Alice",
    "age": 30,
    "active": true
}
# Nie, poniewaz Boolean jest zapisany niepoprawnie. Powinno byc: True.
# Obecne true wyglada na niezdefiowana zmienna. Dla mechaniki Pythona nie jest wazne czy jest stosowany podwojny cudzyslow

# 3. Czy JSON może reprezentować następujące obiekty bezpośrednio?
# - Python tuple
# - Python set
# - Python dict
# - Python None

# | Python |	JSON    |	Uwagi                                    |
# |--------|----------|------------------------------------------|
# | tuple  |	Brak    |	Może zostać zserializowany jako array    |   
# | set    |	Brak    |	Wymaga konwersji do obsługiwanego typu   |    
# | dict   |	object  |	Tak, z ograniczeniami dotyczącymi kluczy |    
# | None   |	null    |	Tak, bezpośrednie mapowanie              |   

# 4. Dlaczego JSON jest formatem tekstowym, a nie natywną strukturą danych Pythona?
# JSON jest formatem wymiany danych. Posiada uniwersalny, tekstowy standard.
# Służy do przesyłania danych między systemami.

# 5. Załóżmy, że przesyłasz dane między aplikacją Rails i aplikacją Python. Dlaczego JSON jest użytecznym formatem wymiany danych między tymi systemami?
# odpowiedź pytanie 4

