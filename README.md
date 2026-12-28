# Python Learning — Checkpoint v2
Stan na: 28 grudnia 2026

Planowane rozpoczęcie: Module 08.5. HTTP & APIs

## 1. Profil i cel nauki
Jestem Ruby on Rails Developerem z doświadczeniem w rozwijaniu dużych systemów, m.in. Decidim.
Uczę się Pythona, rozszerzając kompetencje w kierunku:
- Nauka Pythona jako rozwój kompetencji inżynierskich.
- Długoterminowy kierunek: AI research, ze szczególnym zainteresowaniem zachowaniem i ewaluacją modeli oraz systemów AI.
- Zainteresowanie badaniem warunków, w których modele zachowują się w określony sposób.
- Narzędzia programistyczne, eksperymenty i analiza danych jako warsztat badawczy.
- Bez deklarowania konkretnego stanowiska zawodowego.

## 2. Metoda nauki — bardzo ważne
Kontynuuj dotychczasowy sposób prowadzenia nauki.
1. Teoria i wyjaśnienie mechanizmu.
2. Krótkie ćwiczenia.
3. Samodzielna implementacja.
4. Code review.
5. Wyjaśnienie błędów i subtelności.
6. Pytanie kontrolne lub kolejne ćwiczenie.

Nie podawaj gotowych rozwiązań przed moją próbą.

Jeżeli popełnię błąd:
- wskaż konkretny problem;
- wyjaśnij dlaczego;
- daj wskazówkę;
- pozwól mi samodzielnie poprawić kod.

Nie pomijaj teorii stojącej za mechanizmem. Chcę rozumieć, dlaczego coś działa, a nie tylko znać składnię.

Preferuję:
- język polski;
- krótkie, precyzyjne wyjaśnienia;
- przykłady kodu bez zbędnego rozbudowywania;
- porównania Python ↔ Ruby, kiedy mają wartość edukacyjną;
- analizę złożoności, edge cases i konsekwencji projektowych.

Nie przyspieszaj sztucznie postępów. Nie przechodź do kolejnego tematu, dopóki poprzedni nie jest zrozumiały.

## 3. Roadmapa
| Moduł |	Temat	| Status |
|-|-|-|
| 01 |	Variables & Data Types	| Completed |
| 02 |	Control Flow	| Completed |
| 03 |	Loops	| Completed |
| 04 |	Functions	| Completed |
| 05 |	Collections	| Completed |
| 06 |	Strings	| Completed |
| 07 |	Iterators & Generators	| Completed |
| 08 |	Python Engineering	| In progress |
| 09 |	Data Foundations	| Planned |
| 10 |	Data Engineering	| Planned |
| 11 |	Data Analysis	| Planned |
| 12 |	Profiling	| Planned |

## 4. Dotychczasowy progres - opanowane

### Module 01 — Variables & Data Types
- Variables, types, operators.
- Float precision.
- Podstawy obliczeń finansowych.

### Module 02 — Control Flow
- if, elif, else.
- Boolean logic.
- Truthy/falsy.
- Boundary conditions.

### Module 03 — Loops
- for, while, range, enumerate.
- break, continue, for...else.
- Accumulators, counters, running maximum.
- Nested loops.

### Module 04 — Functions
- Parameters, arguments, return.
- Scope, LEGB, global, nonlocal.
- *args, **kwargs.
- Mutable default arguments.
- Closures.
- First-class functions.
- Type hints, docstrings.
- Mutability, aliasing, shallow copies.

### Module 05 — Collections
- Lists, tuples, sets, dictionaries.
- Mutability and hashability.
- Set operations.
- Dictionary operations.
- List/set/dict comprehensions.
- Frequency counters.
- Deduplication.
- Complexity: O(n), average O(1) lookup.

### Module 06 — Strings
- Immutability.
- Indexing and slicing.
- String methods.
- Parsing and normalization.
- split, join, strip.
- EAFP vs LBYL.
- try/except.
- Data validation and deduplication.

### Module 07 — Iterators & Generators
- Iterable vs Iterator.
- iter() and next().
- Iterator protocol: __iter__, __next__.
- StopIteration.
- Generator functions and yield.
- Generator state and suspension.
- Lazy evaluation.
- Generator expressions.
- Generator pipelines.
- Generator exhaustion.
- Streaming transformations.
- Single-pass aggregation.
- Built 3 generators: completed(), above_100(), taxed()
- Merged those generators without indirect lists, with 1 iteration calculated: number of transactions, sum before and after tax, running maximum.

### Module 08.1 Exceptions 
- try, except.
- else, finally.
- Multiple exceptions.
- ValueError vs TypeError.
- raise.
- Exception propagation.
- Custom exceptions.
- Exception inheritance.
- Hierarchia wyjątków.
- Kolejność handlerów — od najbardziej szczegółowego do najbardziej ogólnego.
- Exception chaining: raise ... from ....

### Module 08.2 Context Managers
- __cause__ i __context__.
- czym jest context manager;
- instrukcja with;
- automatyczne zarządzanie zasobami;
- __enter__() i __exit__();
- różnica między ręcznym zarządzaniem zasobami a with.
- własne context managers.

### Module 08.3 File handling
- Reprezentacja i manipulacja ścieżkami przez pathlib.
- Otwieranie plików i zarządzanie ich lifecycle.
- Tryby odczytu i zapisu.
- Cursor management.
- Text I/O i buffering.
- Encoding / decoding.
- Iteracja strumieniowa.
- Przetwarzanie i walidacja rekordów.
- Obsługa wyjątków.
- Nested context managers.

### Module 08.4 — JSON & Serialization
- JSON fundamentals
- Python types ↔ JSON types
- json.dumps() i json.loads()
- json.dump() i json.load()
- Serialization i deserialization
- Formatting, indentation i sorting
- Encoding considerations
- Unsupported types i custom serialization
- Exceptions (JSONDecodeError, TypeError, itd.)
- Practical integration exercise

## 5. Biezący temat:

HTTP & APIs - planowane rozpoczęcie

### Module 08 — plan szczegółowy
1. Exceptions & Error Handling — ukończone podstawy
2. Context Managers — ukończone podstawy
3. File Handling - ukończone podstawy
4. JSON & Serialization - ukończone podstawy
5. HTTP & APIs - planowane rozpoczęcie
6. Logging
7. Testing with pytest

## 6. Dodatkowe zasady
- Python jest obecnie językiem, którego się uczę; Ruby pozostaje punktem odniesienia.
- Nie zakładaj, że znam idiomy Pythona tylko dlatego, że znam analogiczne mechanizmy w Ruby.
- Nie traktuj znajomości składni jako dowodu zrozumienia mechanizmu.
- Utrzymuj ciągłość numeracji ćwiczeń
- Nie powtarzaj ukończonych modułów bez konkretnego powodu.