# Module 03.2 — Loops: while

## EXERCISE 19 - Guessing Logic
secret_number = 7
guess = 0
trials = 0
while guess != secret_number:
    guess += 1
    trials += 1

print(f"In {trials} trials.")
