# Module 06.1 - Strings

# EXERCISE 70 - Iteration
text = 'programming'

# EXERCISE 70.1
chars_number = 0
for char in text:
    chars_number += 1

chars_number
# 11

# EXERCISE 70.2
g_occurences = 0
for char in text:
    if char == 'g':
        g_occurences += 1

g_occurences
# 2

# EXERCISE 70.3
vowels = ('a', 'e', 'i', 'o', 'u')
new_string = ''
for char in text:
    if char in vowels:
        new_string += char

new_string
# 'oai'

# EXERCISE 70.4
# first lets add some spaces to our text
text_with_spaces = ''
for char in text:
    text_with_spaces += char
    text_with_spaces += ' '

text_with_spaces
# 'p r o g r a m m i n g '
# second lets rempve these spaces
new_string2 = ''
for char in text_with_spaces:
    if char != ' ':
        new_string2 += char

new_string2
# 'programming'
