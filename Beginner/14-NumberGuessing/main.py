import random

EASY_LEVEL_TURN = 10
HARD_LEVEL_TURN = 5

# choose difficulty

def set_difficulty():
    while True:

        level = input("Choose a difficulty. Type 'easy' or 'hard': ")

        if level == 'easy':
            return EASY_LEVEL_TURN
            break
        elif level == 'hard':
            return HARD_LEVEL_TURN
            break
        else:
            print("Please choose between 'easy' and 'hard'.")

# Create a function that check the number and give hint
def checker(target_num, guess_num, turns):
    if target_num > guess_num:
        print("Too Low.")
        return turns - 1
    elif target_num < guess_num:
        print("Too High.")
        return turns - 1
    else:
        print(f"You got it. The answer was {target_num}")

def game():
    print("Welcome to the number guessing game!")
    print("I'm thinking of a number between 1 and 100.")

    target = random.randint(1, 100)

    turns = set_difficulty()

    guess = 0
    while guess != target:
        print(f"You have {turns} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        
        turns = checker(target, guess, turns)
        if turns == 0:
            print(f"You've run out of guesses, you lose.")
            break
        elif guess != target:
            print("Guess again.")
    
game()
