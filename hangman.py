import random

def hangman():
    words = ["python", "code", "alpha", "project", "github"]
    word = random.choice(words)
    guessed_letters = []
    tries = 6

    print("🎯 Welcome to Hangman Game!")
    print("_ " * len(word))

    while tries > 0:
        guess = input("\nGuess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            tries -= 1
            print(f"❌ Wrong guess! {tries} tries left.")
        else:
            print("✅ Good guess!")

        display = ""
        for letter in word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "
        print(display.strip())

        if "_" not in display:
            print("\n🎉 Congratulations! You guessed the word correctly.")
            break

    if tries == 0:
        print(f"\n😞 Game Over! The word was '{word}'.")

if __name__ == "__main__":
    hangman()
