import random
cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
def deal_card():
    u_card = random.choice(cards)
    return u_card
#print(deal_card())
#problem 2 sol (a)
u_cards = []
for i in range(5):
     u_cards.append(random.choice(cards))
#print(u_cards)
#problem 2 (b)
numbers = []
for _ in range(5):
    numbers.append(random.randint(1,10))
#print(f"five random numbers = {numbers}")

#problem 3 sol
#numbers.append[3,4] output = [1,2,[3,4]]
#numbers.extend[3,4], output = [1,2,3,4]
#problem 4 sol
num = [10,20,45,56,66,66,77,88,9,9,9]
def calculate_average(numbers):
    if not numbers:
        return 0
    average = round(sum(numbers)/len(numbers), 2)
    return average
# while True:
#     try:
#         numbers = [float(x) for x in input("Enter numbers separated by commas:\n ").split(",")]
#         print(f"Average = {calculate_average(numbers)}")
#         break
#     except ValueError:
#         print("Only numbers accepted")
#         continue

#problem 5
def find_largest(numbers):
    if not numbers:
        return None
    largest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
    return largest
# while True:
#     try:
#         numbers = [float(x) for x in input("Enter numbers separated commas:\n ").split(",")]
#         print(f"The largest number is {find_largest(numbers)}")
#         break
#     except ValueError:
#         print("Only numbers accepted")
#         continue


'''Problem 6 Sol '''
def even_odd(number):
    if not number:
        return None
    if number % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"
# while True:
#     try:
#         number = int(input("Enter The Number: "))
#         print(even_odd(number))
#         break
#     except ValueError:
#         print("'Wrong Input' \nOnly Integers Accepted")
#         continue

'''Problem Checking prime number'''
def prime_check(number):
    if number < 2:
        return False
    for nums in range(2, int(number**0.5) + 1):
        if number % nums == 0:
            return False
    return True


# while True:
#     try:
#         number = int(input("Enter The Number: "))
#         print(prime_check(number))
#         break
#     except ValueError:
#         print("'Wrong Input'\nOnly Integers Accepted")
#         continue

'''problem 8'''
def calculator(a, b, operation):
    while True:
        if operation in ("add", "sub", "mul", "div"):
            break
        else:
            print("Kindly chose a valid operation from: ('add', 'sub', 'mul', 'div') ")
            continue
    if operation == "add":
        return a+b
    elif operation == "sub":
        return a-b
    elif operation == "mul":
        return a*b
    elif operation == "div":
        if b == 0:
            return "Undefined"
        else:
            return a/b
# result = calculator(a = float(input("Enter 1st Number: ")), b = float(input("Enter 2nd Number: ")),
#                     operation=input("Chose Operation: "
# ) )
# print(result)
'''Problem 9 Sol'''
def calculate_score():
    user_card = []
    score = 0
    for _ in range(4):
        user_card.append(random.choice(cards))
        score = sum(user_card)
        if 11 in user_card and score > 21:
            user_card.remove(11)
            user_card.append(1)
            score = sum(user_card)
            return score
    print(user_card)
print(calculate_score())










