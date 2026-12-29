# Module 08.3 — File Handling

## EXERCISE 173 — Filesystem Integration

# Filesystem:
# project/
# └── data/
#     ├── users.csv
#     ├── orders.csv
#     ├── notes.txt
#     └── archive/
#         └── old_users.csv

# Expected filesystem after execution
# Dla:
# process_csv_files(Path('data'), Path('output/csv'))

# oczekiwany rezultat:
# project/
# ├── data/
# │   ├── users.csv
# │   ├── orders.csv
# │   ├── notes.txt
# │   └── archive/
# │       └── old_users.csv
# └── output/
#     └── csv/
#         ├── users.csv
#         ├── orders.csv
#         └── old_users.csv

# Expected return value: 3

from pathlib import Path

def process_csv_files(source: Path, destination: Path) -> int:
    if not source.exists():
        raise FileNotFoundError(source)

    if not source.is_dir():
        raise NotADirectoryError(source)

    new_catalog_path = (source.parent / destination)
    new_catalog_path.mkdir(parents=True, exist_ok=True)
    counter = 0

    for file_path in source.rglob('*.csv'):
        if file_path.is_file():
            with file_path.open('r', encoding='utf-8') as file:
                content = file.read()

            new_file_path = (new_catalog_path / file_path.name)

            with new_file_path.open('w', encoding='utf-8') as new_file:
                new_file.write(content)

            counter += 1

    return counter

source = Path('/Users/radoslawmilner/Desktop/python_fundamentals/project/data')
destination = Path('output/csv')
process_csv_files(source, destination)
# 3

