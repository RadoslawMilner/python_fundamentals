# Module 04.4 - Functions: Composition & Scope, Closures & First-Class Functions

## EXERCISE 41 - Docstrings
def calculate_average(numbers: list[int | float]) -> float:
    """Calculate average

    Args:
      numbers: List with numbers

    Returns:
      None for invalid data or empty list.
      Float average value for valid data.
    """
    if not numbers or not isinstance(numbers, list):
      return None
    total = 0
    for num in numbers:
      total += num
    return total / len(numbers)

numbers = [1,2,3,3,4,5,6]
calculate_average(numbers)
# 3.4285714285714284
