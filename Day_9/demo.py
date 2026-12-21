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
bids = {}
name = get_name(bids)
print(name)