# Module 08.3 — File Handling

## EXERCISE 129 — seek() and tell()
# predicted output:

# EXERCISE 129.1 - tell()
with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.tell()) # 0
    print(file.read(6)) # Python
    print(file.tell()) # 6

# EXERCISE 129.2 - seek()
with open("sample.txt", "r", encoding="utf-8") as file:
    file.seek(7) # 7
    print(file.readline()) # Ruby

# EXERCISE 129.3 - seek()
with open("sample.txt", "r", encoding="utf-8") as file:
    file.read(6) # Python
    file.seek(0) # 0
    print(file.readline()) # Python

# Remember: seek() does not shift BY x characters. This moves the cursor to position x among the characters. And returns that new positon

