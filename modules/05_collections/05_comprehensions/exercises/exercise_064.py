# Module 05.5 — Collections: Comprehensions

## EXERCISE 64 - Strings
words = ["python", "ruby", "javascript", "go", "java"]
uppercased = [word.upper() for word in words]
uppercased
# ['PYTHON', 'RUBY', 'JAVASCRIPT', 'GO', 'JAVA']
word_lengths = [len(word) for word in words]
word_lengths
# [6, 4, 10, 2, 4]
words_above_4_chars = [word for word in words if len(word) > 4]
words_above_4_chars
# ['python', 'javascript']
uppercased_words_above_4_chars = [word.upper() for word in words if len(word) > 4]
uppercased_words_above_4_chars
# ['PYTHON', 'JAVASCRIPT']
