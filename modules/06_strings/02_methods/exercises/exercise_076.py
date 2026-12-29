# Module 06.2 - Strings: String Methods

## EXERCISE 76 - Parsing & Joining
record = "Alex;32;Warsaw;Engineer"
' | '.join(record.split(';')).replace('Warsaw', 'Wroclaw')
# 'Alex | 32 | Wroclaw | Engineer'
