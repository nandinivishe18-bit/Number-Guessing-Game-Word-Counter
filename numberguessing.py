
# ==========================================
# NUMBER GUESSING GAME
# AND WORD COUNTER
# ==========================================

import random
import string
from collections import Counter


# GAME SETTINGS
LOWER_LIMIT = 1
UPPER_LIMIT = 100
MAX_ATTEMPTS = 10


# 1. Number Guessing Game
def play_game(best_score):
    secret_number = random.randint(LOWER_LIMIT, UPPER_LIMIT)
    attempts = 0
    score = 100

    print("\n========== NUMBER GUESSING GAME ==========")
    print(f"Guess a number between {LOWER_LIMIT} and {UPPER_LIMIT}.")
    print(f"You have {MAX_ATTEMPTS} attempts.")
    print("You lose 10 points for every incorrect guess.")

    while attempts < MAX_ATTEMPTS:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < LOWER_LIMIT or guess > UPPER_LIMIT:
                print("Please enter a number between 1 and 100.")
                continue

        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue

        attempts += 1

        if guess == secret_number:
            print("\nCongratulations! Your guess is correct!")
            break

        elif guess > secret_number:
            print("Too high! Try a smaller number.")

        else:
            print("Too low! Try a bigger number.")

        score = max(0, score - 10)
        print("Attempts used:", attempts)
        print("Current score:", score)

    else:
        print("\nGame over! You have used all your attempts.")
        print("The correct number was:", secret_number)
        score = 0

    print("\n========== GAME RESULT ==========")
    print("Total attempts used:", attempts)
    print("Your final score:", score)

    if score > best_score:
        best_score = score
        print("New best score!")

    print("Best score:", best_score)

    return best_score


# 2. Word Counter
def count_words(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("\nFile not found:", path)
        print("Please make sure sample.txt exists in the project folder.")
        return

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Split text into individual words
    words = text.split()

    # Count word frequencies
    word_counts = Counter(words)

    print("\n========== WORD COUNT RESULT ==========")
    print("Total words:", sum(word_counts.values()))
    print("Unique words:", len(word_counts))

    if not word_counts:
        print("The file is empty or contains no words.")
        return

    print("\nTop 10 Most Common Words")
    print("--------------------------------")
    print(f"{'Word':<15}{'Count':>5}")
    print("--------------------------------")

    for word, count in word_counts.most_common(10):
        print(f"{word:<15}{count:>5}")


# 3. Main Menu
def main():
    best_score = 0

    while True:
        print("\n===================================")
        print("       PROJECT 2: PYTHON TOOLS")
        print("===================================")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            best_score = play_game(best_score)

        elif choice == "2":
            count_words("sample.txt")

        elif choice == "3":
            print("\nThank you for using the program!")
            print("Your best game score:", best_score)
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


# 4. Run the Program
if __name__ == "__main__":
    main()
