import os
import art
def clear_console():
    os.system("cls" if os.name == "nt" else "clear")


bidders = {}  # Store all bids here
should_continue = True

print(art.logo)

while should_continue:
    name = input("What is your name?:\n")
    bid = int(input("What is your bid?\n$"))

    # Save data into dictionary
    bidders[name] = bid

    any_bidders = input("Are there any other bidders? Type 'Yes' or 'No': ").lower()

    if any_bidders == "yes":
        clear_console()
    else:
        should_continue = False
        clear_console()

# Find highest bidder
winner = max(bidders, key=bidders.get)
highest_bid = bidders[winner]

print(f"The winner is {winner} with a bid of ${highest_bid}.")


