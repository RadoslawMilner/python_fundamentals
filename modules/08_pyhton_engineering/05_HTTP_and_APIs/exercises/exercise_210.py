# Module 08.5 — HTTP & APIs

## EXERCISE 210 — HTTP Status Codes

# 1. API przyjęło request do wygenerowania raportu, ale zadanie będzie wykonane asynchronicznie. Który status najlepiej opisuje sytuację?
# 202 Accepted
# Oznacza to przyjęcie requestu do przetwarzania, nie zakończenie operacji.

# 2. Użytkownik jest poprawnie uwierzytelniony, ale nie posiada uprawnień do wykonania operacji. Jaki status jest typowy?
# 403 (Forbidden)
# Oznacza to odmowę dostępu mimo rozpoznanej tożsamości klienta.

# 3. Serwer otrzymał poprawny składniowo JSON, ale dane nie przechodzą walidacji biznesowej. Który status może być odpowiedni?
# 422
# Może oznaczać, że zawartość requestu jest zrozumiała, ale nie może zostać przetworzona.

# 4. API zwróciło 200 OK, ale response body zawiera payment_status: declined. Co wiemy?
# HTTP request został obsłużony poprawnie, ale operacja biznesowa zakończyła się odrzuceniem
# HTTP success i business success to dwie niezależne warstwy wyniku.