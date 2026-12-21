#Blind Auction Project
from Day_9.ART import logo


bids = {}
while True:
    name = input("Enter your name : ").title()
    try:
        price = int(input("Enter your bid: $"))
    except ValueError:
        print("Kindly Enter a valid bidding price")
    bids[name] = price
    while True:
        should_continue = input("Are there any other bidders? yes/no: ").lower().strip()
        if should_continue in ("yes", "no"):
            break
        else:
            print("Kindly type yes or no to continue bidding")
    print("\n"*100)
    if should_continue == "yes":
        continue
    else:
        break

winner = ""
maximum_bid = 0
for bidder in bids:
    bid_amount = bids[bidder]
    if bid_amount >= maximum_bid :
        maximum_bid = bid_amount
        winner = bidder
print(logo)
print(f"Winner of the bidding is {winner}, with biding amount ${maximum_bid}")
print(f"\nAll bidders and their bids\n{bids}")


