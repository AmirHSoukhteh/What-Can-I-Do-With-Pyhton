import pandas as pd

df_nato = pd.read_csv("./nato_phonetic_alphabet.csv")


nato_alphabet_dic = {row.letter: row.code for (index, row) in df_nato.iterrows()}

user_word = input("What is your word?: ").upper()

nato_alphabet_word = [nato_alphabet_dic[letter] for letter in user_word if letter in nato_alphabet_dic.keys()]


print(user_word)
print(nato_alphabet_word)