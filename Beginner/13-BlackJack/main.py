from clear_terminal import clear_terminal
from art import logo
import random

# Create a deal_card() to use list below to return random card
# cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10]

def deal_card():
    """
    Return a random card from deck.
    """
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10]
    card = random.choice(cards)
    return card

# Create a calculate_score function
def calculate_score(cards):
    """
        Take a list of cards and return score of these cards.
    """
    # check blackjack
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    
    # check if score goes above 21 and you have 11, replace it with 1
    if (sum(cards)>21) and (11 in cards):
        cards.remove(11)
        cards.append(1)
    
    return sum(cards)
 
# Create compare function
def compare(user_score, computer_score):
    if user_score == computer_score:
        return "Draw"
    elif computer_score == 0:
        return "lsoe, opponent has Blackjack"
    elif user_score == 0:
        return "Win with a Blackjack"
    elif user_score > 21:
        return "You went over, You lose"
    elif computer_score > 21:
        return "Oppenent went over, You win"
    elif user_score > computer_score:
        return "You win"
    else:
        return "You lose"

def blackjack():
    print(logo)
    user_card = []
    computer_card = []
    is_game_over = False

    # Deal user and computer each 2 cards.
    for _ in range(2):
        user_card.append(deal_card())
        computer_card.append(deal_card())

    while not is_game_over:
        
        user_score = calculate_score(user_card)
        computer_score = calculate_score(computer_card)
        
        print(f"\tYour cards: {user_card}, current score: {user_score}")
        print(f"\tComputer's first card: {computer_card[0]}")

        # if player has blackjack (0) or goes over 21, should end the game.
        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ")
            if user_should_deal == "y":
                user_card.append(deal_card())
            else:
                is_game_over = True

    while computer_score != 0 and computer_score < 17:
        computer_card.append(deal_card())
        computer_score = calculate_score(computer_card)


    print(f"\tYour final cards: {user_card}, final score was: {user_score}")
    print(f"\tComputer's final card: {computer_card}, final score was {computer_score}")
    print(compare(user_score, computer_score))


while input("Do you wnat to play a game of BlackJack? type 'y' or 'n': ")=="y":
    clear_terminal()
    blackjack()