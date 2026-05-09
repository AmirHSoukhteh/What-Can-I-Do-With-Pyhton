import string

alphabet = list(string.ascii_lowercase)
length_alphabet = len(alphabet)

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
text = input("Type your message:\n")
shift = int(input("Type the shift number:\n"))

def encrypt(plain_text, shift_amount):
    cipher_text = ''
    
    for letter in plain_text:
        position = alphabet.index(letter)
        new_position = (position + shift_amount)%length_alphabet
        cipher_text = cipher_text + alphabet[new_position]
    
    print(f"Your encoded message is {cipher_text}")


def decrypt(cipher_text, shift_amount):
    plain_text = ''

    for letter in cipher_text:
        position = alphabet.index(letter)
        new_position = (position - shift_amount)%length_alphabet
        plain_text = plain_text + alphabet[new_position]

    print(f"Your decoded message is {plain_text}")

if direction=="encode":
    encrypt(plain_text=text, shift_amount=shift)
elif direction == "decode":
    decrypt(cipher_text=text, shift_amount=shift)
