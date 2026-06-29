import random
import sys


def find_indexes(word, letter):
    indexes = []

    for index, letter_in_word in enumerate(word):
        if letter == letter_in_word:
            indexes.append(index)

    return indexes

def choose_level():
    while True:
        print("""Dostępne poziomy gry:
        1 - Łatwy (10 szans, powtórzenie litery bez konsekwencji)
        2 - Średni (8 szans, powtórzenie litery bez konsekwencji)
        3 - Trudny (5 szans, powtórzenie litery odbiera szansę""")

        level = int(input("Wybierz poziom (1,2,3): "))

        if level in [1,2,3]:
            return level

def show_state_of_game():
    print()
    print(user_word)
    print("Pozostało " + str(lives) + " prób")
    print("Użyte litery:", used_letters)
    print()


###

with open("words.txt", "r", encoding="utf-8") as f:
    words = [line.strip() for line in f]

word = random.choice(words)

used_letters = []
user_word = []

for _ in word:
    user_word.append("_")


level = choose_level()

if level == 1:
    lives = 10
elif level == 2:
    lives = 8
elif level == 3:
    lives = 5

print("Wylosowane słowo ma " + str(len(user_word)) + " liter")
print(user_word)


while True:
    letter = input("Podaj literę: ")

    if letter in used_letters:
        print("Litera " + letter + " była już użyta")
        if level == 3:
            lives -= 1
    else:
        used_letters.append(letter)
        found_indexes = find_indexes(word, letter)

    if len(found_indexes) == 0:
        print("W zgadywanym słowie nie ma takiej litery :-(")
        lives -= 1

        if lives == 0:
            print("Wykorzystano wszystkie szanse. Koniec gry :-(")
            print("Szukane słowo: " + word)
            sys.exit(0)
    else:
        for index in found_indexes:
            user_word[index] = letter

        if "".join(user_word) == word:
            print("Hasło odgadnięte :-)")
            print(word)
            sys.exit(0)

    show_state_of_game()