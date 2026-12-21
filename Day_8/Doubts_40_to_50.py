word = "hello"
output_text = ""
'''for letter in word:
    output_text += letter + "-"
print(output_text)'''    # output = h-e-l-l-o-
# METHOD 2
output_text = ""
for letter in word:
    if output_text != "":
        output_text += "-"
    output_text += letter
    print(output_text)
print(f"final output is: {output_text}")
# ] Problem 49, Write code that counts how many characters are in a message without using len(). Use a loop and a counter.
message = input("Enter Your message here: ")
count = 0
for char in message:
    count += 1
print(f"Total charectors in your message = {count}")
# ] Problem 50
'''Create a function that builds and returns a new string containing each input character in lowercase. Do not use
.lower() on the entire string.'''
def new(message):
    new_message = ""
    for letters in message:
        new_message += letters
    return new_message
print(new(message))

    