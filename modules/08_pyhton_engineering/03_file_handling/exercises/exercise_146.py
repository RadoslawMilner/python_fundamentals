# Module 08.3 — File Handling

## EXERCISE 146 — open() and the buffering parameter
# no sample file this time

with open('sample.txt', 'w', buffering=1, encoding='utf-8') as file:
    file.write('Python')

    print(file.tell())

    file.write('\n')

    print(file.tell())

    file.write('Ruby')

    print(file.tell())

    print(file.closed)

print(file.closed)

# Operacja        |	Kursor (tell()) |	Zdarzenie
# write('Python') |	6	              | Brak znaku nowej linii, bufor nie jest opróżniany
# write('\n')	    | 7	              | Line buffering powoduje flush()
# write('Ruby')	  | 11	            | Brak znaku nowej linii, zapis pozostaje w buforze
# Wyjście z with	| —	              | Zamknięcie pliku i opróżnienie bufora

# Stan pliku:
# - Wewnątrz with: file.closed == False.
# - Po with: file.closed == True.

# file.tell() i stan bufora opisują dwie różne rzeczy.
# - tell() informuje o aktualnej pozycji w strumieniu.
# - flush() dotyczy przekazywania danych z bufora do kolejnej warstwy I/O.
# Dlatego opróżnienie bufora nie oznacza resetowania kursora.

