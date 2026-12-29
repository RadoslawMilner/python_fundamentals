# Module 06.2 - Strings: String Methods

## EXERCISE 74 - Validation
filenames = [
    "report.csv",
    "image.png",
    "data.json",
    "backup.csv",
    "notes.txt"
]
new_list = [filename for filename in filenames if filename.endswith('.csv')]
new_list
# ['report.csv', 'backup.csv']
