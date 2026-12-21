import random
computre_choice = random.randint(1,10)
user_choice = int(input("Guess The Computer's Chosen Number from 1 to 10: "))
if computre_choice != user_choice:
    print("You Lose, Computer chose =", computre_choice)
else:
    print("You Won! Computer chose =", computre_choice)
