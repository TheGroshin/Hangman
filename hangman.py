import random

# This is a terminal program to play the game hangman
# Accept user input for word or give an option of a random pre saved word
# Guesses do not exceed 6 tries
# Show letter within word if guessed correctly

print("Welcome to hangman! You can only guess wrong 6 times!")

guesses = 0
word_bank = ["word", "again", "treat", "failure"]
random_word = random.choice(word_bank)
word_as_list = list(random_word)
user_guess_list = []

while len(user_guess_list) != len(word_as_list):
    user_guess_list.append("_")

while guesses != 6:
    print(user_guess_list)
    user_guess = input("Please make a letter guess: ")

    if user_guess in word_as_list:
        index = word_as_list.index(user_guess)
        user_guess_list[index] = user_guess
        print("You got a letter!")
        print()
    else:
        print()
        print("You guessed wrong.")
        print()
        guesses += 1
else:
    print("You ran out of tries! Please play again!")

# TODO: Change logic to accept words with multiple of the same letter
# TODO: Allow user input instead of just using pre determined list
# TODO: Wrap code in loop to allow for replayability