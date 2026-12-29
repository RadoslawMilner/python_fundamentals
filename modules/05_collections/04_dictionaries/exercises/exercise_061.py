# Module 05.4 — Collections: Dictionaries

## EXERCISE 61 - Frequency Counter
words = ["apple", "banana", "apple", "orange",
         "banana", "apple", "pear", "orange"]
new_dict = dict()
for word in words:
    if word in new_dict:
        new_dict[word] += 1
    else:
        new_dict[word] = 1

new_dict
# {'apple': 3, 'banana': 2, 'orange': 2, 'pear': 1}
