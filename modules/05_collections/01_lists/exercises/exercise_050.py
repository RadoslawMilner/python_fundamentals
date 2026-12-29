# Module 05.1 — Collections: Lists

## EXERCISE 50 - Remove Duplicates
numbers = [1, 2, 3, 2, 4, 1, 5, 3, 6]
new_list = []
for num in numbers:
    if num not in new_list:
      new_list.append(num)

# wpisalem sobie jako draft: "if already num in new_list". W VS code. Patrze a on podkresla mi tylko 'already'.
# wiec zlozylem pelne zdanie w po ang. gpt. nawet rubim nie mozna napisac tak idiomatycznego zdania (za wyjatkiem mockow/spec-ów z shouldą).
# do glowy by mi nie przyszlo taka prostotoa wyrazenia. dlatego szukalem po count, dokumentacji, remove, del etc.
