print("Welcome to the secret auction program.")

from clear_terminal import clear_terminal
from art import logo

print(logo)

bids = {}

def winner(bidding_record):

    persons = list(bids.keys())
    winner = ""
    highest_bid = 0

    for key, values in bids.items():
        if highest_bid<values:
            winner = key
            highest_bid = values

    return winner, highest_bid


bidding_finished = False
while not bidding_finished:

    name = input("What is your name?: ")
    price = int(input("What's your bid?: $"))

    bids[name]=price

    condition = input("Are There any other bids? Type y('YES') or n('NO'). \n")

    if condition=="y":
        clear_terminal()
    else:
        clear_terminal()
        winner, price = winner(bids)
        print(f"The winners is {winner} with a bid of ${price}")
        bidding_finished = True