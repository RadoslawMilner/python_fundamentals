# Module 06.2 - Strings: String Methods

## EXERCISE 78 — Data Normalization Pipeline
raw_emails = [
    "  Alex@Example.com ",
    "MARIA@GMAIL.COM",
    " john@example.com ",
    "",
    "   ",
    "Peter@Yahoo.com"
]
# lets add duplicated values. I am aware of fact, that after normalization, there will be 2x [''].
raw_emails.extend(raw_emails)
raw_emails
[
    '  Alex@Example.com ',
    'MARIA@GMAIL.COM',
    ' john@example.com ',
    '',
    '   ',
    'Peter@Yahoo.com',
    '  Alex@Example.com ',
    'MARIA@GMAIL.COM',
    ' john@example.com ',
    '', 
    '   ',
    'Peter@Yahoo.com'
]

def normalize_emails(raw_emails):
    result = []
    seen = set()
    for email in raw_emails:
        normalized_email = email.strip().lower()
        if normalized_email == '' or normalized_email in seen:
            continue
        seen.add(normalized_email)
        result.append(normalized_email)

    return result

normalize_emails(raw_emails)
# ['alex@example.com', 'maria@gmail.com', 'john@example.com', 'peter@yahoo.com']
