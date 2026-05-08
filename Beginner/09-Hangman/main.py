# global variable
import random
from art import stages, logo
from word_list import hangman_words

print(logo)

# Randomly choose a word from WORD_BANK and asign it to chosen word.abs
chosen_word = random.choice(hangman_words)

# Check if guess is in chosen word.
word_length = len(chosen_word)
display = ["_"]*word_length

end_of_game = False
lives = 6

while not end_of_game:
    guess = input("Guess a letter: ").lower()

    if guess in display:
        print(f"You already guess {guess}. \n")

    elif guess in chosen_word:
        for index in range(word_length):
            letter = chosen_word[index]
            if guess == letter:
                display[index] = letter
        print(" ".join(display) , end="\n")
    
    else:
        print(" ".join(display) , end="\n")
        print(f"You gueeed {guess}, and it's wrong, you lose a life!")
        print(stages[lives])
        lives -= 1
        print(f"You have {lives} lives.\n")

    # When game should stop? 
    if "_" not in display:
        print("You won")
        end_of_game=True
    
    elif lives==0:
        print(stages[0])
        print("Died! Sorry, better luck next time.\n")
        print(f"The word was {chosen_word}")
        end_of_game=True

    