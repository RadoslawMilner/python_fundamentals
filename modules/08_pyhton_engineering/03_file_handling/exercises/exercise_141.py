# Module 08.3 — File Handling

## EXERCISE 141 — File iteration vs readlines()
# same file

with open('sample.txt', 'r', encoding='utf-8') as file:
    for line in file:
        print(repr(line))

    print(file.tell())

    file.seek(0)

    print(repr(next(file)))
    print(repr(next(file)))

    print(file.tell())

# predict:
# 1. Jakie będą trzy linie wydrukowane przez pierwszą pętlę?
# Python\n
# Ruby\n
# Java

# 2. Jaka będzie pozycja kursora po zakończeniu pętli?
# 16

# 3. Co zwrócą dwa wywołania next(file) po seek(0)?
# seek(0)
# Ustawia pozycję strumienia na początku pliku. Nie oznacza to kontynuowania poprzedniego odczytu.
next(file)  # 'Python\n'
next(file)  # 'Ruby\n'

# 4. Jaka będzie pozycja kursora po drugim next()?
file.tell()  # 12

