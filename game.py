import random

# List of 5 predefined words
word_list = ["apple", "tiger", "water", "phone", "bread"]

# Choose a random word
secret_word = random.choice(word_list)

# Create a list of underscores _ _ _ _
hidden_word = ["_"] * len(secret_word)

# Keep track of wrong guesses
wrong_guesses = 0
max_wrong = 6

# Store guessed letters
guessed_letters = []

print("🎮 Welcome to Hangman!")
print("Guess the word:")
print(" ".join(hidden_word))

# Game loop
while wrong_guesses < max_wrong and "_" in hidden_word:
    guess = input("\nEnter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single alphabet letter.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if letter is in the secret word
    if guess in secret_word:
        print("✅ Correct guess!")

        # Reveal the letter in the word
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                hidden_word[i] = guess
    else:
        wrong_guesses += 1
        print(f"❌ Wrong guess! You have {max_wrong - wrong_guesses} tries left.")

    # Show progress
    print("Word: " + " ".join(hidden_word))

# End of game
if "_" not in hidden_word:
    print("\n🎉 Congratulations! You guessed the word:", secret_word)
else:
    print("\n💀 Game Over! The word was:", secret_word)
