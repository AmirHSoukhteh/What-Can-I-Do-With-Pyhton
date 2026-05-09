import string

alphabet = list(string.ascii_lowercase)
length_alphabet = len(alphabet)

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
text = input("Type your message:\n")
shift = int(input("Type the shift number:\n"))

def ceasar(start_text, shift_amount, cipher_direction):
    end_text = ''

    if cipher_direction == "decode":
        shift_amount *= -1

    for letter in start_text:
        position = alphabet.index(letter)
        new_position = (position + shift_amount)%length_alphabet
        end_text = end_text + alphabet[new_position]


    print(f"Here's the {cipher_direction}d message: {end_text}")

ceasar(text, shift, direction)
