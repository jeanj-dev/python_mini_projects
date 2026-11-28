# A Number guessing game
# Computer picks a random number from 1 through 100
# The player has up to 10 guesses to find the secret number

import random


def get_valid_guess():
    """Get a valid guess."""
    while True:
        try:
            user_guess = int(input("Guess a number from 1 to 100. "))
        except ValueError:
            print("Wrong input! Please enter a whole number.")
            continue
        
        if (user_guess < 1 or user_guess > 100):
            print("Out of range. Please enter a number between 1 and 100.")
            continue

        return user_guess


def play_guessing_game():
    """Play guessing game."""

    secret_number = random.randint(1, 100)
    number_of_guesses = 0
    maximum_guesses = 10

    game_over = False

    print(f"Guess a number from 1 to 100. You have {maximum_guesses} guesses.")

    while not game_over:
        user_guess = get_valid_guess()
        number_of_guesses += 1

        # Check for a win first so a correct final guess counts
        if user_guess == secret_number:
            print(f"You are correct after {number_of_guesses} guess{'es' if number_of_guesses != 1 else ''}.")
            game_over = True

        elif number_of_guesses == maximum_guesses:
            print("You reached the maximum number of guesses.")
            print(f"The correct number was {secret_number}.")
            game_over = True

        elif user_guess > secret_number:
            print("Guess lower!")

        else:
            print("Guess higher!")

        if not game_over:
            guesses_left = maximum_guesses - number_of_guesses
            print(f"You have {guesses_left} guess{'es' if guesses_left != 1 else ''} left.")


play_guessing_game()