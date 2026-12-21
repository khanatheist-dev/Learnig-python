alphabet = "abcdefghijklmnopqrstuvwxyz"


def cipher(original_text, shift, direction):
    result = ""
    if direction == "decode":
        shift = -shift
    shift = shift % len(alphabet)
    for letters in original_text:
        if letters not in alphabet:
            result += letters
        else:
            old_position = alphabet.index(letters)
            new_position = (old_position + shift) % len(alphabet)
            result += alphabet[new_position]
    return result

while True:
# Direction validation
    while True:
        direction = input("Type 'encode' to encrypt and 'decode' to decrypt the message: ").strip().lower()
        if direction in ("encode", "decode"):
            break
        else:
            print("\nkindly enter valid direction")
# Input message
    message = input("Enter your message here: ").lower()
#Validation of shift Amount
    while True:
        try:
            shift_amount = int(input("Enter shift amount: "))
            break
        except ValueError:
            print("Kindly Enter a valid integer:> ")
#call of function
    output = cipher(original_text=message, shift=shift_amount, direction=direction)
    print(f"your {direction}d message is:> {output}")
#validation of continue or exist
    while True:
        choice = input("Type 'Y' to continue or 'N' to end the task:> ").upper()
        if choice in ("Y", "N"):
            break
        else:
            print("Kindly enter 'Y' or 'N'")
    if choice == 'N':
        print("Thank for using Caesar Cipher, good bye!")
        break





