# Module 07.2 — Generators

## EXERCISE 90 — Lazy evaluation w praktyce
records = [100, 200, 300, 400, 500]
def process_all(records):
    return [num * 2 for num in records]

def process_one_by_one(records):
    for num in records:
        yield num * 2

type(process_all(records))
# <class 'list'>
type(process_one_by_one(records))
# <class 'generator'>
processed_records = process_one_by_one(records)
next(processed_records)
# 200
# 'Sprawdź, czy pozostałe elementy zostały już przetworzone.' -> aby sprawdzic pozostałe/kolejne elementy, nalezy kolejno wywoływać do skutku/do StopIteration error.
# Poniewaz generator zawiesza wykonanie wraz z yield. Wiec kolejne elementy nie zostana przetworzone, do momentu kolejnego zadania ich generacji-produkcji.
next(processed_records)
# 400

# IMPORTANT: lista records już istnieje w pamięci. Generator nie sprawia, że dane wejściowe przestają zajmować pamięć.
# Oszczędność dotyczy przede wszystkim kolekcji wynikowej.
# Przy 10 milionach rekordów:
# - lista wynikowa musi przechowywać 10 milionów wartości;
# - generator może produkować wartości pojedynczo, bez tworzenia drugiej, ogromnej kolekcji.
# Oczywiście generator może również przetwarzać dane wejściowe pochodzące ze strumienia lub pliku, bez wcześniejszego ładowania całego zbioru do pamięci.
