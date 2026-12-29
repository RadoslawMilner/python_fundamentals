# Module 06.2 - Strings: String Methods

## EXERCISE 75 - Searching
text = "Python is great. Python is powerful."
text.find('Python')
# 0
text.find('powerful')
# 27
text.find('Ruby')
# -1
text.index('Ruby')
# Traceback (most recent call last):
#   File "<python-input-206>", line 1, in <module>
#     text.index('Ruby')
#     ~~~~~~~~~~^^^^^^^^
# ValueError: substring not found
