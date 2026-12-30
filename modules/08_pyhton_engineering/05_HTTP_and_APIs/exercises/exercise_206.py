# Module 08.5 — HTTP & APIs

## EXERCISE 206 — HTTP Fundamentals

# 1. Czym jest HTTP?
# Protokołem komunikacyjnym
# HTTP określa zasady wymiany wiadomości między uczestnikami komunikacji.

# 2. Kto standardowo inicjuje HTTP Request?
# Client
# W podstawowym modelu request–response klient inicjuje żądanie.

# 3. Co oznacza statelessness?
# Każde żądanie jest niezależne na poziomie protokołu
# Protokół nie wymaga automatycznego zachowywania kontekstu poprzedniego żądania.

# 4. Który transport wykorzystuje HTTP/3?
# QUIC nad UDP
# HTTP/3 korzysta z QUIC, który działa nad UDP.

# Bonus question: wyjaśnij własnymi słowami, dlaczego HTTP jest stateless, mimo że serwer może przechowywać sesję użytkownika.
# Kazde ządanie powinno zawierać informacje potrzebne do jego obsługi. Statelessness dotyczy protokołu, a nie całej architektury aplikacji.
# To aplikacja i/lub serwer powinno zawierać zasady/benefity/plusy dostępów/utrzymania lub nie sesji usera.
# API jest bardzo dobrym ku temu przykładem. Wielokrotnie user (lub obecnie model/agent AI) potrzebuje pobrać 1 informację z danej konkretnej lokalizacji API
# Zatem jest wystosowane ządanie do tego konkretnego zasobu. Bez względu na historię, sesję. To tak jak nagle klient przychodzi do sklepu, chce kupić 1 jabłko i wychodzi.