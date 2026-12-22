def main():
    import random

    words = ["manhwa", "fantasy", "anime", "manga", "mage", "elves"]
    hints = {"manhwa": "A name for Korean Comics widely read. Usually adapted into dramas",
             "fantasy": "The version of hangman being played",
             "anime": "A Japanese form of animation; called cartoon by its haters",
             "manga": "A name for Japanese comics. Usually adapted into animations",
             "mage": "Someone who casts and studies magic",
             "elves": "A fantasy race known for being in tune with nature"}

    # Dashboard
    print("Welcome to Hangman\n"
          "Fantasy Version 🐦‍🔥\n")

    input("Press 'Enter' ↵ to continue...")


    # Defining the game loop function
    def hangman():

        # Reset game variables
        secret_word = random.choice(words)
        hint = hints[secret_word]
        guessed_letters = []
        attempts = 6

        while attempts > 0:

            # Display guessed letters
            for letter in secret_word:
                if letter in guessed_letters:
                    print(letter, end=" ")
                else:
                    print("_", end=" ")

            print(f"\n{hint}")
            print(f"Attempts remaining: {attempts}\n")

            # Get user input
            guess = input("Enter your guess: ").lower()

            # Error Handling
            if len(guess) != 1 or not guess.isalpha():
                print("Enter only one alphabetic character.")
                continue

            # Prevent repeated guesses
            if guess in guessed_letters:
                print("You've already guessed that letter!")
                continue

            guessed_letters.append(guess)

            # Check guess
            if guess in secret_word:
                print("Correct!")
            else:
                print("Wrong!")
                attempts -= 1

            # Check successful guess
            if all(letter in guessed_letters for letter in secret_word):
                print("Congratulations! 🍾")
                print("You guessed the word!")
                break

        else:
            print(f"Game Over! The word was {secret_word}.")


    # Setting up game looping
    while True:

        hangman()

        while True:
            play_again = input("Would you like to play again? (y/n): \n").lower()

            if play_again == "n":
                print("Thank you for playing")
                exit()

            elif play_again == "y":
                break

            else:
                print("Please enter y or n.")
                continue


if __name__ == "__main__":
    main()