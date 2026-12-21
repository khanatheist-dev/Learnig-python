# ] Problem 40, Write a for loop that prints each character of the word Python on a separate line
word = "python"
for i in word:
    print(i)
# ] Problem 41, Write a loop that prints every character in hello on the same line, separated by a dash.
word = "hello"
letter = ""
for i in word:
    letter += i + "_"
print(letter)
#]Problem 42, Create alphabet = list("abcdefghijklmnopqrstuvwxyz"). Print the first, third, and last items using indexes.
alphabet = list("abcdefghijklmnopqrstuvwxyz")
print(alphabet)
print(alphabet[alphabet.index('a')])
print(alphabet[alphabet.index('c')])
print(alphabet[alphabet.index('z')])
#] Problem 43, Use .index() to find the indexes of a, m, and z in the alphabet list. Do not hard-code the results.
print(alphabet.index('a'),alphabet.index('m'), alphabet.index('z'))
# ] Problem 44, Predict the output of the code.
fruits = ["apple", "pear", "orange"]
'''print(fruits.index("pear"))          # Output is 1
print(fruits[2])                     # output is orange
'''
# ] Problem 45,What happens if .index() looks for kiwi in the fruits list? Run it, identify the error, and describe one way to,prevent it
#print(fruits.index('kiwi'))
# VolueError list.index(x), x not in list, to prevent this error,we should append kivi in fruits
fruits.append("kivi")
print(fruits.index('kivi'))
#] Problem 46, Build the string hello one character at a time using output_text = "" and += inside a loop
word = "hello"
output_text = ""
for letter in word:
    output_text += letter
print(output_text)
#]Problem 47,Move the initialization of output_text inside the loop in your previous exercise. Run it and explain why the final result changes
for letter in word:
    output_text = ""
    output_text += letter
    print(output_text)
print(output_text) #when output_text = "" inside the loop then all the letters of word do not assemble in a line
# ] Problem 48, Use if letter in alphabet and if letter not in alphabet to classify characters from a, Z, 7, and a space.
charactor = input("Enter a charactor: ")
for i in alphabet:
    if charactor in alphabet:
        verdict = f"{charactor} is in the list"
    else:
        verdict = f"{charactor} is not in the list"
print(verdict)
# ] Problem 49, Write code that counts how many characters are in a message without using len(). Use a loop and a counter.
'''message = input("Enter Your message here: ")
count = 0
for char in message:
    count+= char
print(count) '''  #Need help to write this code
# ] Problem 50
'''Create a function that builds and returns a new string containing each input character in lowercase. Do not use
.lower() on the entire string.'''
#Need your help in this problem too