# Module 06.3 - Strings: Error Handling & Robust Parsing

## EXERCISE 81 - EAFP vs LBYL
values = ["42", "abc", "-15", "3.14", ""]

# LBYL — Look Before You Leap.
def convert_lbyl(value):
    if value.isdigit():
        return int(value)

# EAFP - Easier to Ask Forgiveness than Permission.
def convert_eafp(value):
    try:
        return int(value)
        # return float(value)
    except ValueError:
        return 'Invalid value'

[convert_lbyl(value) for value in values]
# [42, None, None, None, None]
[convert_eafp(value) for value in values]
# [42, 'Invalid value', -15, 'Invalid value', 'Invalid value'] - with int
[convert_eafp(value) for value in values]
# [42.0, 'Invalid value', -15.0, 3.14, 'Invalid value'] - with float
