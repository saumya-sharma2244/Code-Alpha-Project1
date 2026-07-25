import random

# List of predefined words
words = ["python", "computer", "hangman", "programming", "developer"]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum wrong attempts
attempts_left = 6

print("=" * 50)
print("        WELCOME TO HANGMAN GAME")
print("=" * 50)
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses.\n")

# Game loop
while attempts_left > 0:

    # Display current word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Attempts Left:", attempts_left)
    print("Guessed Letters:", " ".join(guessed_letters))

    # Check if player has guessed the word
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word correctly.")
        break

    # Take user input
    guess = input("\nEnter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check duplicate guess
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print("Correct Guess!")
    else:
        attempts_left -= 1
        print("Wrong Guess!")

# If user loses
if attempts_left == 0:
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")