# Module 06.2 - Strings: String Methods

## EXERCISE 77 - Practical Data Cleaning
emails = [
    "  Alex@Example.com ",
    "maria@gmail.com",
    " JOHN@EXAMPLE.COM  ",
    "peter@yahoo.com "
]
new_list = [email.strip().lower() for email in emails]
# ['alex@example.com', 'maria@gmail.com', 'john@example.com', 'peter@yahoo.com']
