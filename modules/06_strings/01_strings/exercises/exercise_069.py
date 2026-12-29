# Module 06.1 - Strings

## EXERCISE 69 - Immutability

# EXERCISE 69.1
text = "python"
text[0].upper()
# 'P'
text
'python'
text[0] = 'P'
# Traceback (most recent call last):
#   File "<python-input-35>", line 1, in <module>
#     text[0] = 'P'
#     ~~~~^^^
# TypeError: 'str' object does not support item assignment
text.capitalize()
# 'Python'
text
# 'python'

# EXERCISE 69.2
# Answer: I really didn't know. Till I done 3rd subtask. Both slicing and upper RETURN string. Not modify it.
# # Therefore we can return output and asign it to new variable. Because, as proven before, the string is immutable.

# EXERCISE 69.3
new_string = text[:1].upper() + text[1:]
new_string
# 'Python'
