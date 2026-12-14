Task1_Hangman.py

import random

words = ["python", "apple", "college", "computer", "program"]

secret_word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time.")

while wrong_guesses < max_attempts:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses left:", max_attempts - wrong_guesses)

    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You guessed the word:", secret_word)
        break

    guess = input("Enter one letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")

    elif guess in guessed_letters:
        print("You already guessed that letter.")

    elif guess in secret_word:
        guessed_letters.append(guess)
        print("Correct guess!")

    else:
        guessed_letters.append(guess)
        wrong_guesses += 1
        print("Wrong guess!")

if wrong_guesses == max_attempts:
    print("\nGame over! The word was:", secret_word)
