# Module 08.3 — File Handling

## EXERCISE 152 — pathlib.Path: working with file paths
from pathlib import Path

path = Path('data/sample.txt')

# predicted for:
print(path.name) # sample.txt
print(path.stem) # sample
print(path.suffix) # .txt
print(path.parent) # data
print(path.is_absolute()) # False

