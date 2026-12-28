# Module 04.3 - Functions: Advanced Parameters

## EXERCISE 33 - Variable Arguments (*args)
def calculate_average(*args):
    if args:
        result = 0
        count = 0
        for num in args:
            result += num
            count += 1
        return result / count
    else:
        return None

calculate_average(10, 20, 30)
# 20.0
calculate_average(5, 15)
# 10.0
calculate_average()
# >>>
# Podejście	Zachowanie - return None	Brak wyniku. Poniewaz dane moga byc puste dla sredniej. Moga tez byc ujemne. Natomiast nie jest to taki sam cel jak dla znalezienia najwiekszej, gdzie wtedy konieczne sa dane.
