import random


def choose_word():
    """
    Pick and return one random word from a small predefined list.
    """
    words = ["python", "code", "alpha", "intern", "program"]
    return random.choice(words)

def display_word_progress(secret_word, guessed_letters):
    """
    Show the word progress with guessed letters and underscores.
    For example: "p _ t h o n"
    """
    result = []
    for ch in secret_word:
        if ch in guessed_letters:
            result.append(ch)
        else:
            result.append("_")
    return " ".join(result)

def hangman():
    print("========== HANGMAN GAME ==========")
    secret_word = choose_word()          # the word to be guessed
    guessed_letters = []                 # letters the user has tried
    wrong_guesses = 0
    max_wrong_guesses = 6

    print(f"\nI have chosen a word. It has {len(secret_word)} letters.")
    print(f"You are allowed up to {max_wrong_guesses} incorrect guesses.")
    print("Try to guess the word one letter at a time.\n")

    # Main game loop
    while True:
        current_display = display_word_progress(secret_word, guessed_letters)
        print("Current word: ", current_display)
        print(f"Wrong guesses: {wrong_guesses} / {max_wrong_guesses}")
        print("Guessed letters: ", " ".join(guessed_letters) if guessed_letters else "None")

        # Take input from the user
        guess = input("\nEnter a letter: ").strip().lower()

        # Validate the input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a SINGLE alphabet letter only.\n")
            continue

        if guess in guessed_letters:
            print("You already tried that letter. Please pick a new one.\n")
            continue

        guessed_letters.append(guess)

       
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.\n")
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is NOT in the word.\n")

        all_guessed = all(ch in guessed_letters for ch in secret_word)
        if all_guessed:
            print("🎉 Congratulations! You guessed the word!")
            print(f"The word was: {secret_word}")
            break

        if wrong_guesses >= max_wrong_guesses:
            print("💀 Game Over! You used all your guesses.")
            print(f"The word was: {secret_word}")
            break

    print("\nThanks for playing Hangman! Goodbye.\n")


if __name__ == "__main__":
    hangman()
