# Module 08.3 — File Handling

## EXERCISE 174 — File Processing: Practical Integration

from pathlib import Path

def process_transactions(source: Path, destination: Path) -> int:
    if not source.exists():
        raise FileNotFoundError(source)

    if not source.is_file():
        raise IsADirectoryError(source)
    
    counter = 0
    valid_currencies = { 'EUR', 'USD', 'PLN', 'GBP' }

    with source.open('r', encoding='utf-8') as source_file:
        header = next(source_file, None)
        if header is None:
            return 0

        with destination.open('w', encoding='utf-8') as destination_file:
            for line in source_file:
                stripped_line = line.rstrip('\r\n')

                try:
                    front_id, amount, currency = stripped_line.split(',')
                except ValueError:
                    continue # wiersz bez dokładnie 3 pól -> pomiń

                try:
                    int_id = int(front_id)
                    float_amount = float(amount)
                except ValueError:
                    continue # nieprawidłowe ID lub kwota -> pomiń

                if currency not in valid_currencies:
                    continue # nieprawidłowa waluta -> pomiń

                str_front_id = str(int_id)
                str_amount = str(float_amount)

                valid_line = ','.join([str_front_id, str_amount, currency]) + '\n'
                destination_file.write(valid_line)
                counter += 1

    return counter

source = Path('transactions.txt')
destination = Path('valid_transactions.csv')
process_transactions(source, destination)
# 5

# Przetwarzanie strumieniowe
# Teraz masz rzeczywisty pipeline:
# Read line
#    ↓
# Strip newline
#    ↓
# Split fields
#    ↓
# Validate structure
#    ↓
# Convert types
#    ↓
# Validate currency
#    ↓
# Serialize
#    ↓
# Write


