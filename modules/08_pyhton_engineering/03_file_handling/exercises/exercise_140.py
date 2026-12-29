# Module 08.3 — File Handling

## EXERCISE 140 — seek() with partial reads
# same file

with open('sample.txt', 'r', encoding='utf-8') as file:
    first = file.read(6)
    position_1 = file.tell()

    file.seek(0)
    second = file.readline()
    position_2 = file.tell()

    third = file.read(4)
    position_3 = file.tell()

    print(repr(first))
    print(position_1)

    print(repr(second))
    print(position_2)

    print(repr(third))
    print(position_3)

# predict:
# 1. Jakie wartości znajdą się w first, second i third?
# first: Python
# second: Python\n
# third: Ruby

# 2. Jakie będą wartości position_1, position_2 i position_3?
# position_1: 6
# position_2: 7
# position_3: 11

# 3. Dlaczego position_2 nie wynosi 6, skoro second zawiera tylko sześć liter?
# poniewaz ponad 6 liter zawiera równiez koniec lini - \n, ktory jest 7-mym znakiem.

