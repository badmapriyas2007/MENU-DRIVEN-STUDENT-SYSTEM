import random

# List of words
words = ["python", "hangman", "developer", "computer", "keyboard"]

# Choose random word
word = random.choice(words)

guessed_letters = []
attempts = 6

print("🎮 Welcome to Hangman Game!")

while attempts > 0:
    # Display word
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word.strip())
    print("Attempts left:", attempts)

    # User input
    guess = input("Enter a letter OR full word: ").lower()

    # 🔥 FULL WORD GUESS
    if len(guess) > 1:
        if guess == word:
            print("\n🎉 You guessed the full word correctly:", word)
            break
        else:
            attempts -= 1
            print("❌ Wrong full word guess!")

    # 🔹 SINGLE LETTER GUESS
    elif guess.isalpha():
        if guess in guessed_letters:
            print("⚠ Already guessed this letter!")
        elif guess in word:
            guessed_letters.append(guess)
            print("✅ Correct letter!")
        else:
            attempts -= 1
            print("❌ Wrong letter!")

    else:
        print("⚠ Invalid input!")

    # Check if all letters guessed
    if all(letter in guessed_letters for letter in word):
        print("\n🎉 Congratulations! You won!")
        print("The word was:", word)
        break

# Game over
if attempts == 0:
    print("\n💀 Game Over! The word was:", word)
