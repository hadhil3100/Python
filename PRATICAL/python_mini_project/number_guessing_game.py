import random

def generate_number():
    return random.randint(1, 100)

def get_guess():
    return int(input("Enter your guess (1-100): "))

def check_guess(secret_number, guess):
    if guess > secret_number:
        print("Too High")
        return False
    elif guess < secret_number:
        print("Too Low")
        return False
    else:
        print("Correct!")
        return True

def play_game():
    secret_number = generate_number()
    attempts = 0

    while True:
        guess = get_guess()
        attempts += 1

        if check_guess(secret_number, guess):
            print("Attempts =", attempts)
            break

def main():
    print("Welcome to Number Guessing Game!")
    play_game()

main()