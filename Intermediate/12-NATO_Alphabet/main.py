import pandas as pd

df_nato = pd.read_csv("./nato_phonetic_alphabet.csv")

nato_alphabet_dic = {row.letter: row.code for (index, row) in df_nato.iterrows()}





def generate_phonetic():
    user_word = input("What is your word?: ").upper()
    
    try:
        nato_alphabet_word = [nato_alphabet_dic[letter] for letter in user_word]
    except KeyError:
        print("Sorry only letters in the alphabet please.")
        generate_phonetic()
    else:
        print(user_word)
        print(nato_alphabet_word)

generate_phonetic()
