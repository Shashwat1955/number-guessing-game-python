"""
Project: Number Guessing Game (CLI)
Author: Shashwat
Skills Used: Python, Random Module, Loops, Error Handling, Functions

Description:
A command-line number guessing game where the user has limited attempts
to guess a randomly generated number. Includes input validation and
professional program structure.
"""

import random


def play_game():
    secret_number = random.randint(1,10)
    print("Number guessing game started(Number will be between 1-10)")

    attempts = 5
    while True:
        print("Attempts Left =",attempts)

        try:
            guess = int(input("Enter your guess:"))
        except:
            print("Enter a valid number")
            continue
        attempts = attempts - 1

        if guess == secret_number:
            print("Correct guess🥳")
            break
        elif guess < secret_number:
            print("Too Low⬇️")
        else:
            print("Too High⬆️")
        
        if attempts == 0:
            print("Game Over")
            print("Secret Number was:",secret_number)
            break

if __name__ == "__main__":
    play_game()