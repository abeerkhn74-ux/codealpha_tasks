import random

words = [
    # Technology
    "python", "computer", "software", "keyboard", "database",
    "programming", "developer", "internet", "website", "javascript",

    # Education
    "university", "student", "teacher", "classroom", "assignment",
    "knowledge", "education", "examination", "notebook", "research",

    # Nature
    "mountain", "river", "forest", "ocean", "waterfall",
    "rainbow", "sunshine", "thunder", "volcano", "desert",

    # Animals
    "elephant", "giraffe", "penguin", "crocodile", "butterfly",
    "dolphin", "kangaroo", "tiger", "leopard", "cheetah",

    # Food
    "chocolate", "sandwich", "pineapple", "strawberry", "hamburger",
    "watermelon", "potato", "pancake", "broccoli", "avocado",

    # Countries
    "pakistan", "canada", "australia", "germany", "japan",
    "brazil", "turkey", "france", "italy", "argentina",

    # Sports
    "football", "cricket", "basketball", "volleyball", "badminton",
    "swimming", "tennis", "hockey", "baseball", "gymnastics",

    # Professions
    "engineer", "doctor", "architect", "programmer", "scientist",
    "designer", "journalist", "photographer", "electrician", "mechanic",

    # General
    "adventure", "friendship", "happiness", "journey", "discovery",
    "beautiful", "creativity", "imagination", "celebration",

    # Space
    "universe", "galaxy", "astronaut", "telescope", "planet",
    "satellite", "meteor", "asteroid", "gravity", "constellation"
]

while True:

    secret_word = random.choice(words)

    print("\nWelcome to Hangman!")
    print("A random word has been selected.")

    hidden_word = ["_" for letter in secret_word]

    print("\nGuess the word:")
    print(" ".join(hidden_word))

    attempts = 6
    guessed_letters = []

    print("\nYou have 6 attempts to guess the word.")

    while attempts > 0 and "_" in hidden_word:

        print("\nWord:", " ".join(hidden_word))
        print("Remaining attempts:", attempts)

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")

            for index in range(len(secret_word)):
                if secret_word[index] == guess:
                    hidden_word[index] = guess

        else:
            print("Wrong guess!")
            attempts -= 1

    # Win or Lose conditions
    if "_" not in hidden_word:
        print("\nCongratulations! You won!")
        print("The correct word was:", secret_word)

    else:
        print("\nGame Over! You lost.")
        print("The correct word was:", secret_word)

    # Play Again
    play_again = input(
        "\nDo you want to play again? (yes/no): "
    ).lower()

    if play_again != "yes":
        print("Thanks for playing Hangman!")
        break
    