# Module 04.2 - Functions — Parameters, Arguments & Scope

# Excercise 29 - Mutable Objects (Code Analysis)
numbers = [1, 2, 3]
def add_number(collection, number):
    collection.append(number)

add_number(numbers, 4)
print(numbers) # Output: [1, 2, 3, 4]
# itemy w liście są segregowalne, zmienialne, mogą mieć zduplikwoane wartości
# zatem lista moze zostac poddana zmianie. ponadto, z dokumentacji czytam ze lista jest sekwencja. ponadto z dokumentacji rozumiem, ze jest mutable.
# nie, funkcja nie uzyla return. ta funkcja mutuje obiekt. nic nie zwraca.
