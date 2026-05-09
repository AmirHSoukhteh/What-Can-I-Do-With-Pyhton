import string
from art import caesar_logo

print(caesar_logo)

alphabet = list(string.ascii_lowercase)
length_alphabet = len(alphabet)

def ceasar(start_text, shift_amount, cipher_direction):
    end_text = ''

    if cipher_direction == "decode":
        shift_amount *= -1

    for char in start_text:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = (position + shift_amount)%length_alphabet
            end_text = end_text + alphabet[new_position]
        else:
            end_text += char


    print(f"Here's the {cipher_direction}d message: {end_text}")


should_continue = True
while should_continue:

    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))

    ceasar(text, shift, direction)

    result = input("Type 'y' if you want to go again. Otherwise type anything.\n").lower()

    if result == "y":
        continue
    else:
        print("Good Bye!")
        should_continue = False

