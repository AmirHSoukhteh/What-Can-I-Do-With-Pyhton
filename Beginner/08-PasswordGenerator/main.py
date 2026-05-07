print("Welcome to PyPassword Generator")

import random
import string

nr_letters = int(input("How many letters would you like in your password? "))
nr_symbols = int(input("How many symbols would you like? "))
nr_numbers = int(input("How many numbers would you like? "))

words = []

words.extend(random.choices(string.ascii_letters, k=nr_letters))
words.extend(random.choices(string.punctuation, k=nr_symbols))
words.extend(random.choices(string.digits, k=nr_numbers))

random.shuffle(words)
password = "".join(words)

print(password)