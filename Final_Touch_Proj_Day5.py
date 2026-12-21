import random

uppercase = [chr(c) for c in range(ord('A'), ord('Z') + 1)]
lowercase = [chr(c) for c in range(ord('a'), ord('z') + 1)]
digits = [chr(c) for c in range(ord('0'), ord('9') + 1)]
special_chars = [chr(c) for c in range(ord('!'), ord('/') + 1)] + [chr(c) for c in range(ord(':'), ord('@') + 1)]
password = []
psd_level = input("Kindly choose the level of password, easy/ moderate/hard: ").strip()
if psd_level != "easy" and psd_level != "moderate" and psd_level != "hard":
    print("Kindly choose the level of password as with correct spelling:  easy/ moderate/ hard")
    exit()
#Easy level
if psd_level == "easy":
    user_input1 = int(input("How many lower case letters would you like to use? "))
    user_input2 = int(input("How many upper case letters would you like to use? "))
    for char in range(user_input1):
        password.append(random.choice(lowercase))
    for char in range(user_input2):
        password.append(random.choice(uppercase))
# Moderate Level
elif psd_level == "moderate":
    user_input1 = int(input("How many lower case letters would you like to use? "))
    user_input2 = int(input("How many upper case letters would you like to use? "))
    user_input3 = int(input("How many digits would you like to use? "))
    for char in range(user_input1):
        password.append(random.choice(lowercase))
    for char in range(user_input2):
        password.append(random.choice(uppercase))
    for char in range(user_input3):
        password.append(random.choice(digits))
# Hard Level
elif psd_level == "hard":
    user_input1 = int(input("How many lower case letters would you like to use? "))
    user_input2 = int(input("How many upper case letters would you like to use? "))
    user_input3 = int(input("How many digits would you like to use? "))
    user_input4 = int(input("How many special characters would you like to use? "))
    for char in range(user_input1):
        password.append(random.choice(lowercase))
    for char in range(user_input2):
        password.append(random.choice(uppercase))
    for char in range(user_input3):
        password.append(random.choice(digits))
    for char in range(user_input4):
        password.append(random.choice(special_chars))
random.shuffle(password)
password = "".join(password)
print(f"Your password is:  \n      {password}")

