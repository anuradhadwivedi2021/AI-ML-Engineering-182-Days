# Mini Project - Number Guessing Game

import random

secret = random.randint(1, 10)
attempts = 0

while True:
    guess = input("Guess a number between 1 and 10: ")

    if not guess.isdigit():
        print("Enter a valid number")
        continue

    guess = int(guess)

    if guess < 1 or guess > 10:
        print("Choose between 1 and 10")
        continue

    attempts += 1

    if guess == secret:
        print("Correct guess!")
        print("Attempts:", attempts)
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")

