

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
                   'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
while True:
    direction = input("Type 'encode' to encrypt and 'decode' to decrypt the message: ").lower()
    if direction in ("encode", "decode"):
        break
    else:
        print("\nkindly enter valid direction")

message = input("Enter your message here: ").lower()
while True:
    try:
        shift_amount = int(input("Enter shift amount: "))
        break
    except ValueError:
        print("Kindly Enter a valid integer:> ")

def cipher(original_text, shift, direction):
    result = ""
    if direction == 'encode':
        for letters in original_text:
            if letters not in alphabet:
                result += letters
            else:
                new_position = (alphabet.index(letters) + shift)%len(alphabet)
                result += alphabet[new_position]

    if direction == 'decode':
        for letters in original_text:
            if letters not in alphabet:
                result += letters
            else:
                new_position = (alphabet.index(letters) - shift) % len(alphabet)
                result += alphabet[new_position]
    return result

output = cipher(original_text=message,shift=shift_amount,direction=direction)
print(f"Your {direction}d message is:> {output}")
while input("Type 'Y' to continue and 'N' to end task: ").upper() == 'Y':
    while True:
        direction = input("Type 'encode' to encrypt and 'decode' to decrypt the message: ").lower()
        if direction in ("encode", "decode"):
            break
        else:
            print("\nkindly enter valid direction")

    message = input("Enter your message here: ").lower()
    while True:
        try:
            shift_amount = int(input("Enter shift amount: "))
            break
        except ValueError:
            print("Kindly Enter a valid integer:> ")

    output = cipher(original_text=message, shift=shift_amount, direction=direction)
    print(f"Your {direction}d message is:> {output}")
else:
    exit()

