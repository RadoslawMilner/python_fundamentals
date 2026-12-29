# Module 08.2 — Context Managers

## EXERCISE 111 — Exception during resource usage
with Connection() as connection:
    connection.fetch_data()
    raise ValueError("Invalid financial data")

print("Program continues")

# Nie uruchomilem kodu

# EXERCISE 111.1 - Przewidź dokładny output:
# Connecting...
# Fetching financial data...
# Disconnecting...
# Następnie Python wyświetli traceback zakończony: ValueError: Invalid financial data

# EXERCISE 111.2 - Czy disconnect() zostanie wykonane?
# Yes. After all __exit__() is still a function.
# I has to done, what it has in its block. 
# Python calls this exit method and pass its info about exception
# If the exception occures and if it won't be suppressed.

# EXERCISE 111.3 - Czy print("Program continues") zostanie wykonane?
# No. Because the program will stop in this case, due to occurring propagating an exception.

# EXERCISE 111.4 - Czy __exit__() zwróci None, True czy False?
# None. Disconnect and the exit do not return anything.

# EXERCISE 111.5 - Czy wyjątek zostanie stłumiony?
# No.

# Przepływ wykonania
# 1. Wywołanie __enter__()
# 2. Wykonanie operacji
# 3. Występuje ValueError
# 4. Python wywołuje __exit__()
# 5. Wykonuje się disconnect()
# 6. __exit__() zwraca None
# 7. Wyjątek propaguje dalej

