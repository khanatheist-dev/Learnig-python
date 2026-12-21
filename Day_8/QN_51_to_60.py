#] Problem 52, Explain in plain language what position % len(alphabet) achieves when alphabet has 26 items
"""
Explanation with example
"""
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
                   'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
lenth = len(alphabet) #26
message = input("Enter Your Message Here: ")
shift = int(input("Enter shift amount: "))
encrypt_message = ""
for letters in message:
    position = alphabet.index(letters) # if message = hello, then position as 7,4,11,11,14
    shifted_position = position + shift # if message = z, and shift = 7 then shifted_position = 32 if we use 32 % 25 then r = 7
    encrypt_position = shifted_position % len(alphabet) #Now if message = z, and shift = 7 then shifted_position = 7
    encrypt_message += alphabet[encrypt_position]
print(f"Encrypted message = {encrypt_message}")
#Problem 53
#The letter x has index 23. Calculate the shifted index for a forward shift of 5 using modulo 26. Which letter is selected?
print(alphabet[(alphabet.index('x') + 5)%len(alphabet)]) # Output is c


