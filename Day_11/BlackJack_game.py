import random
from Art import logo
cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]

'''Two deal cards for both'''
def deal_cards():
    return [random.choice(cards), random.choice(cards)]

'''Calculating Score'''
def calculate_score(hand):
    score = sum(hand)
    while score > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)
        score = sum(hand)
    return score

# checking for BlackJack hand
def is_blackjack(hand):
    if len(hand) == 2 and sum(hand) == 21:
        return True
    return False

#compare score of both player
def compare(player_cards, dealer_cards):
    p_score = calculate_score(player_cards)
    d_score = calculate_score(dealer_cards)
    if is_blackjack(player_cards) and is_blackjack(dealer_cards):
        return "You both have BlackJack, its draw"
    if is_blackjack(player_cards):
        return "You have BlackJack, you Won"
    if is_blackjack(dealer_cards):
        return "Dealer has BlackJack, you lose"
    if p_score > 21:
        return "You went over, you lose"
    if p_score > d_score:
        return "You win"
    if d_score > 21:
        return "dealer went over, you win"
    if p_score < d_score:
        return "You lose"
    return "Its a draw"

#play the game
def play():
    print(logo)
    player_cards = deal_cards()
    dealer_cards = deal_cards()

    #Player Turns
    while True:
        p_score = calculate_score(player_cards)

        print(f"Your cards: {player_cards}\nAnd score: {p_score}")
        print(f"One card of dealer: {dealer_cards[0]}")
        if is_blackjack(player_cards) or is_blackjack(dealer_cards) or p_score > 21:
            break
        if input("Want to draw another card?: yes/no => ").strip().lower() == "yes":
            player_cards.append(random.choice(cards))
        else:
            break
    # Dealer Turns
    if not is_blackjack(player_cards) and not is_blackjack(dealer_cards) and p_score <= 21:
        while calculate_score(dealer_cards) < 17:
            dealer_cards.append(random.choice(cards))
     #Result

    print(f"Your final hand: {player_cards}, score: {calculate_score(player_cards)}")
    print(f"Dealer's final hand: {dealer_cards}, score: {calculate_score(dealer_cards)}")
    print(compare(player_cards, dealer_cards))
play()
while input("Play again?: yes/no => ") == "yes":
    play()











