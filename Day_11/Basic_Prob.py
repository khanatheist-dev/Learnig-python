import random

'''Prob 1 sol'''
cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
num = [1,2,3]
def deal_card(deck):
    return random.choice(deck)
# print(deal_card(cards))
# print(deal_card(num))
'''Prob 2 sol'''
numbers = []
for _ in range(5):
    numbers.append(deal_card(cards))
#print(numbers)
'''Prob 4 Sol'''
def calculate_average(numbers):
    total = 0
    for i in numbers:
        total += i
        average = total/len(numbers)
    return round(average,2)
#print(calculate_average(numbers))
'''Prob 5 Sol'''
num = []
def find_largest(number):

    for i in range(1000):
        num.append(random.randint(i, i+i))
        random.shuffle(num)
    largest = num[0]
    for i in num:
        if i > largest:
            largest = i
    return largest
#print(find_largest(num))
'''Problem 6 Sol'''
def check_even_odd(number):
    if number % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"
number = int(input("Enter a number to verify even odd: "))
print(check_even_odd(number))
'''my self problem'''
def check_prime(number):
    for i in range(2, int(number**0.5) +1):
        if number < 2:
            return "Only natural number > 1, accepted"
        if number % i == 0:
            return "It's a Prime number"
        else:
            return "It is not a Prime number"
number = int(input("Enter a number to verify Prime: "))
print(check_prime(number))


def calculate_score(hand):
    score = sum(hand)
    while score > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)
        score = sum(hand)








