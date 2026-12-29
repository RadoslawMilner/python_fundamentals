# Module 06.1 - Strings

## EXERCISE 71 - Membership & String Methods
text = "Data Engineering with Python"

# EXERCISE 71.1
"Python" in text
# True

# EXERCISE 71.2
"Ruby" in text
# False

# EXERCISE 71.3
vowels = ('a', 'e', 'i', 'o', 'u')
result = ''.join([char for char in text if char in vowels])
# join przyjmuje dowolny iterable stringów, więc nie musisz najpierw tworzyć listy. then even:
# result = ''.join(char for char in text if char in vowels)
result
# 'aaieeiio'

# EXERCISE 71.4
text.replace(' ', '')
# 'DataEngineeringwithPython'

# EXERCISE 71.5
text.lower()
# 'data engineering with python'

# EXERCISE 71.6
text.count('a')
# 2

# EXERCISE 71 - Bonus question -> Answer: because string in pyhton is case sensitive. 
'p' == 'P'
# False
# strings 'p' and 'P' are different values
