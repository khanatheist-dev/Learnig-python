# Blind Auction Project

try:
    from Day_9.ART import logo
except ImportError:
    logo = "=== BLIND AUCTION ==="


def get_name(existing_bids):
    """Ask for a non-empty, unique bidder name."""
    while True:
        name = input("Enter your name: ").strip().title()
        if not name:
            print("Name cannot be empty.")
        elif name in existing_bids:
            print(f"'{name}' has already placed a bid. Use a different name.")
        else:
            return name


def get_bid():
    """Keep asking until the user enters a valid positive whole number."""
    while True:
        try:
            price = int(input("Enter your bid: $"))
        except ValueError:
            print("Kindly enter a valid whole number for your bid.")
            continue
        if price <= 0:
            print("Bid must be greater than $0.")
            continue
        return price


def ask_continue():
    """Return True if there are more bidders."""
    while True:
        answer = input("Are there any other bidders? yes/no: ").lower().strip()
        if answer in ("yes", "no"):
            return answer == "yes"
        print("Kindly type 'yes' or 'no'.")


def main():
    print(logo)
    bids = {}

    while True:
        name = get_name(bids)
        bids[name] = get_bid()
        more = ask_continue()
        print("\n" * 100)  # hide previous bids from the next bidder
        if not more:
            break

    maximum_bid = max(bids.values())
    winners = [name for name, bid in bids.items() if bid == maximum_bid]

    print(logo)
    if len(winners) == 1:
        print(f"Winner of the bidding is {winners[0]}, with a bid of ${maximum_bid}.")
    else:
        print(f"It's a tie between {', '.join(winners)}, each bidding ${maximum_bid}.")

    print("\nAll bidders and their bids:")
    for name, bid in sorted(bids.items(), key=lambda item: item[1], reverse=True):
        print(f"  {name}: ${bid}")


if __name__ == "__main__":
    main()