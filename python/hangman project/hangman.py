import random
import string
from words import words  # Assuming this is a valid list of words

def get_valid_word(words):
    word = random.choice(words)  # Randomly chooses a word from the list
    while '-' in word or ' ' in word:  # Avoid words with hyphens or spaces
        word = random.choice(words)
    return word.upper()  # Ensure the word is uppercase for consistency

def hangman():
    word = get_valid_word(words)
    word_letters = set(word)  # Unique letters in the word
    alphabet = set(string.ascii_uppercase)  # All uppercase letters
    used_letters = set()  # Tracks guessed letters

    lives = 6  # Number of attempts allowed

    print("Welcome to Hangman!")
    while len(word_letters) > 0 and lives > 0:
        # Display used letters and lives remaining
        print(f"\nYou have {lives} lives left and have used these letters: {' '.join(used_letters)}")

        # Current word status (e.g., W _ R _)
        word_list = [letter if letter in used_letters else '-' for letter in word]
        print("Current word: ", ' '.join(word_list))

        # Get user input
        user_letter = input("Guess a letter: ").upper()
        if user_letter in alphabet - used_letters:
            used_letters.add(user_letter)
            if user_letter in word_letters:
                word_letters.remove(user_letter)  # Remove correctly guessed letter(s)
                print(f"Good job! {user_letter} is in the word.")
            else:
                lives -= 1  # Wrong guess
                print(f"{user_letter} is not in the word. You lose a life.")
        elif user_letter in used_letters:
            print("You have already used that letter. Try again.")
        else:
            print("Invalid character. Please try again.")

    # Game Over messages
    if lives == 0:
        print(f"Sorry, you lost! The word was {word}.")
    else:
        print(f"Congratulations! You guessed the word: {word}.")

# Run the game
hangman()
