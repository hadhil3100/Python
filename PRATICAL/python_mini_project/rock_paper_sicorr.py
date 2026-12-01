import random

def get_computer_choice():
    choices = ["rock","paper","scissors"]
    return random.choice(choices)

def get_player_choice():
    return input("enter rock / paper / scissors: ").lower()

def check_winner(player,computer):
    if player == computer:
        return print("IT's draw")
    elif (player == "rock" and computer == "scissors") or \
             (player == "scissors" and computer == "paper") or \
             (player == "paper" and computer == "rock"):
            return "You Win!"
    else:
         print("computer win!")
   

def play_game():
    while True:
        player = get_player_choice()
        computer = get_computer_choice()

        print("you choice: ", player)
        print("computer choice: ", computer)

        result = check_winner(player, computer)

        if result == "You Win!":
             print("🎉 You Win! Game Over!")
             break
        elif result == "computer win":
             print("😢 You Lose! Try Again!")

        else:
             print("🤝 Draw! Try Again!")

def main():
    print("🎮 ROCK PAPER SCISSORS GAME")
    play_game()



main()