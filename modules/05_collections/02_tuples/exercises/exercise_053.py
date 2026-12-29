# Module 05.2 — Collections: Tuples

## EXERCISE 53 - Returning Multiple Values
# first approach
def calculate_stats(numbers):
    def calculate_smallest():
        smallest = numbers[0]
        for num in numbers:
            if num < smallest:
                smallest = num
        return smallest

    def calculate_largest():
        largest = numbers[0]
        for num in numbers:
            if num > largest:
                largest = num
        return largest

    def calculate_total():
        total = 0
        for num in numbers:
            total += num
        return total

    return (
        calculate_smallest(),
        calculate_largest(),
        calculate_total()
    )

# second approach
def calculate_stats(numbers):
    smallest = numbers[0]
    largest = numbers[0]
    total = 0
    for num in numbers:
        if num < smallest:
            smallest = num
        if num > largest:
            largest = num
        total += num

    return (smallest, largest, total)

# Why tuple is a good choice:
# - ordered: order of results matters. Min, max, sum.
# - immutable: returned results set should not be accidently modified.
# - duplicates allowed: different stats can have identical values
