# Module 08.4 — JSON & Serialization

## EXERCISE 196 - Cross-record validation: Unique IDs

# 1. Jakiej struktury danych użyjesz do przechowywania wcześniej napotkanych identyfikatorów?
# kolekcji set

# 2. W którym miejscu pętli powinieneś sprawdzać unikalność ID?
# W process_transactions(), ponieważ ta funkcja zarządza iteracją i zna historię przetwarzania.
# w innym przypadku musielibysmy przekazac argument do validate_transaction
# Ale wtedy funkcja zaczyna odpowiadać za dwie różne rzeczy:
# - poprawność pojedynczego rekordu;
# - poprawność rekordu względem historii zbioru.

# 3. Kiedy powinieneś dodać ID do struktury przechowującej identyfikatory?
# nastepnie po dodaniu transakcji do prawidlowych jesli transakcja jest prawidlowa

