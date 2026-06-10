import random

def play_hangman():
    # 1. Setup a small list of 5 predefined words
    word_bank = ["python", "coding", "program", "hangman", "laptop"]
    secret_word = random.choice(word_bank)
    
    # Track guessed letters and remaining attempts
    guessed_letters = []
    attempts_left = 6  # Limit incorrect guesses to 6

    print("--- Welcome to Hangman! ---")

    while attempts_left > 0:
        # Display the current word progress
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nWord:", display_word.strip())
        print(f"Attempts left: {attempts_left}")
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")

        # Check if the player won
        if "_" not in display_word:
            print("\n Congratulations! You guessed the word correctly!")
            break

        # Get player input
        guess = input("Guess a letter: ").lower().strip()

        # Basic input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print(" You already guessed that letter!")
            continue

        # Process the guess
        guessed_letters.append(guess)

        if guess in secret_word:
            print(f" Good job! '{guess}' is in the word.")
        else:
            print(f" Oops! '{guess}' is not in the word.")
            attempts_left -= 1

    else:
        # Executes if the while loop completes without a 'break' (player ran out of attempts)
        print(f"\n Game Over! The correct word was: '{secret_word}'")

# Run the game
if __name__ == "__main__":
    play_hangman()