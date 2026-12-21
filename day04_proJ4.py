import random
import ASC_ART
computer_choice = random.choice(ASC_ART.charactors)
user_choice = int(input("Select your choice 0 for Rock, 1 for Paper, 2 for Scissors: : "))
if user_choice != 0 and user_choice != 1 and user_choice != 2:
    print("You chose an invalid option")
    exit()
if user_choice == 0:
    user_choice = ASC_ART.rock
elif user_choice == 1:
    user_choice = ASC_ART.paper
else:
    user_choice = ASC_ART.scissors
if user_choice == ASC_ART.rock and computer_choice == ASC_ART.paper:
    result = 'Computer Won'
elif user_choice== ASC_ART.paper and computer_choice == ASC_ART.scissors:
    result = 'Computer Won'
elif user_choice == ASC_ART.scissors and computer_choice == ASC_ART.rock:
    result = 'Computer Won'
elif computer_choice == ASC_ART.rock and user_choice == ASC_ART.paper:
    result = 'You Won!'
elif computer_choice == ASC_ART.paper and user_choice == ASC_ART.scissors:
    result = 'You Won!'
elif computer_choice == ASC_ART.scissors and user_choice == ASC_ART.rock:
    result = 'You Won!'
else:
    result = 'It is a Draw'
print(f"Your choice is {user_choice}\nComputer choice is {computer_choice}\nResult => {result}")

