# Module 08.2 — Context Managers

## EXERCISE 110 — Resource Lifecycle Management
class Connection:
    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.disconnect()

    def connect(self):
        print('Connecting...')

    def disconnect(self):
        print('Disconnecting...')

    def fetch_data(self):
        print('Fecthing financial data...')

with Connection() as connection:
    connection.fetch_data()

# Connecting...
# Fetching financial data...
# Disconnecting...

# A. Lifecycle ownership
# Klasa Connection odpowiada za cały cykl życia połączenia.
# Kod korzystający z połączenia nie musi wiedzieć, jak je zamknąć.
# To separacja odpowiedzialności:
# - użytkownik obiektu wykonuje operacje;
# - context manager zarządza zasobem.
# B. Exception safety
# disconnect() powinno wykonać się również po wyjątku. Przykładowo:
# with Connection() as connection:
    # connection.fetch_data()
    # raise ValueError("Invalid data")

# Mimo wyjątku Python wywoła __exit__().
# __exit__() nie gwarantuje, że samo zamknięcie połączenia się powiedzie. Gwarantuje próbę wykonania metody sprzątającej.

