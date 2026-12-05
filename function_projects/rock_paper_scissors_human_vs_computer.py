# This program simulates a game of Rock, Paper, Scissors
# computer vs human

import random 

def get_valid_name():
    """Get valid name from user input."""

    while True:
        name = input("Enter your name: ").strip()
        if not name:
            print("Invalid input! Please enter a name.")
            continue

        if not name.replace(" ", "").isalpha():
            print("Invalid input! Names should contain letters and spaces only.")
            continue

        return name


def get_valid_choice(choices):
    """Get valid choice input from user."""
    
    while True:
        human_player = input("Type your choice (rock, paper, scissors): " ).strip().lower()
    
        if human_player in choices:
            return human_player
    
        print("Invalid choice! Try again!")


def get_round_outcome(human_player, computer_player):
    """Get the round outcome of the players."""
    
    if human_player == computer_player:
        return "tie" 
     
    elif (
        (human_player == 'rock' and computer_player == 'scissors') or
        (human_player == 'paper' and computer_player == 'rock') or
        (human_player == 'scissors' and computer_player == 'paper')
    ):
        return "human"

    else:
        return "computer"


def display_final_result(human_score, computer_score, player_name):
    """Display both scores and announce the final result."""

    print(f"Total score for you: {human_score} points")
    print(f"Total score for computer: {computer_score} points")

    if human_score > computer_score:
        print(f"🏆 Awesome, {player_name.title()}! You win the game.")
    elif human_score < computer_score:
        print("🏆 Computer wins the game!")
    else:
        print("🤝 The game is a tie!")


def run_game():
    """Run a 10-round game of rock, paper, scissors."""

    choices = ('rock', 'paper', 'scissors')
    computer_score = 0
    human_score = 0

    player_name = get_valid_name()
    print(f"Hi {player_name.title()}! Welcome to a 10-round game of rock, paper, scissors! Human vs Machine!\n")

    for round_num in range(10):
        human_player = get_valid_choice(choices)
        computer = random.choice(choices)

        print(f"You chose: {human_player} | Computer chose: {computer}")
        round_outcome = get_round_outcome(human_player, computer)

        if round_outcome == "tie":
            print(f"Round {round_num + 1}: Tie!\n")
        elif round_outcome == "human":
            human_score += 1
            print(f"Round {round_num + 1} 🎆 you win this round\n")
        else:
            computer_score += 1
            print(f"Round {round_num + 1} 🎆 computer wins this round\n")

    display_final_result(human_score, computer_score, player_name)


run_game()
