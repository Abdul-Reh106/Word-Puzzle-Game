import json
import random

from game import WordPuzzleGame


def load_word_bank():
    try:
        with open("word_bank.json", "r") as file:
            word_bank = json.load(file)

        return word_bank

    except FileNotFoundError:
        print("Word bank file was not found.")
        return []

    except json.JSONDecodeError:
        print("There is a problem with the word bank file.")
        return []
def save_score(word, score, result,attempts_used):
    try:
        with open("score_history.json", "r") as file:
            history = json.load(file)
    except FileNotFoundError:
        history = []
    except json.JSONDecodeError:
        history = []
    game_record = {
        "word": word,
        "score": score,
        "result": result,
        "number of attempts": attempts_used
    }
    history.append(game_record)

    with open("score_history.json", "w") as file:
        json.dump(history, file, indent=4)
        
def display_word_bank():
    word_bank = load_word_bank()
    if len(word_bank)==0:
        print("\n There are no words available in the word bank")
        return
    print("---------- WORD BANK ----------")
    for item in word_bank:
        print("\nWord: ", item["word"])
        print("hint: ", item["hint"])
        print("Category: ", item["category"])
        
def display_score_history():
    try:
        with open("score_history.json", "r") as file:
            history = json.load(file)
    except FileNotFoundError:
        print("\nNo score history found.")
        return
    except json.JSONDecodeError:
        print("\nInvalid score history file.")
        return
    if len(history) == 0:
        print("\nNo score history found.")
        return
    print("---------- SCORE HISTORY ----------")
    for number, game in enumerate(history, start = 1):
        print(f"\nGame {number}:")
        print("Word: ", game["word"])
        print("Score: ", game["score"])
        print("Result: ", game["result"])
        print("Number of attempts used: ", game["number of attempts"])
def play_game():
    word_bank = load_word_bank()

    if len(word_bank) == 0:
        print("There are no words available to play.")
        return

    selected_word = random.choice(word_bank)

    game = WordPuzzleGame(
        selected_word["word"],
        selected_word["hint"]
    )

    print("\n---------------------------------------- ")
    print("          WELCOME TO WORD PUZZLE GAME")
    print("------------------------------------------")

    print("Attempts:", game.attempts)
    print("Score:", game.score)

    while not game.is_game_over():
        print("\nWord:", game.display_pattern())
        guess = input("Enter a letter or type hint: ")
        if guess.lower().strip() == "hint":
            result = game.use_hint()
        else:
            result = game.make_guess(guess)
        print(result)
        print("Attempts remaining:", game.attempts)
        print("Score:", game.score)
        
        if game.is_word_complete():
            attempts_used = 6 - game.attempts
            game.score += 20
            if game.score > 100:
                game.score = 100

            print("\nCongratulations! You guessed the word!")
            print("The word was:", game.word)
            print("Final score:", game.score)

            save_score(
                game.word,
                game.score,
        "Won",
        attempts_used
    )

            break
        
        if game.attempts == 0:
            game.score = 0
            attempts_used = 6

            print("\nGame Over!")
            print("The word was:", game.word)
            print("Final score:", game.score)

            save_score(
                game.word,
                game.score,
                "Lost",
                attempts_used
            )
            
def add_new_word():
    word_bank = load_word_bank()
    word = input("\n Enter the new word: ").strip().lower()
    if word == "":
        print("Invalid Word.")
        return
    if not word.isalpha():
        print("Invalid Word. Word must contain only letters.")
        return
    for item in word_bank:
        if item["word"].lower()== word:
            print("This word already exists in the word bank.")
            return
    hint = input("Enter the hint for new word: ").strip()
    if hint == "":
        print("Invalid Hint.")
        return
    category = input("Enter the category for new word: ").strip()
    if category == "":
        print("Invalid Category.")
        return
    new_word={
        "word": word,
        "hint": hint,
        "category": category
    }
    word_bank.append(new_word)
    with open("word_bank.json", "w") as file:
        json.dump(word_bank, file, indent=4)
    print("\nNew word added successfully to the word bank.")

def search_word():
    word_bank = load_word_bank()
    search = input("\nEnter the word to search: ").strip().lower()
    if search == "":
        print("Search Word cannot be empty.")
        return
    found = False
    for item in word_bank:
        if item["word"].lower() == search:
            print("\nWord found in the word bank:")
            print("Word: ", item["word"])
            print("Hint: ", item["hint"])
            print("Category: ", item["category"])
            found = True
            break
    if not found:
        print("Word not found in the word bank.")
def filter_by_category():
    word_bank = load_word_bank()
    category = input("\nEnter the category to filter: ").strip().lower()
    if category == "":
        print("Category cannot be empty.")
        return
    found = False
    print(f"\nWords in the category '{category}':")
    for item in word_bank:
        if item["category"].lower() == category:
            print("-", item["word"])
            found = True
    if not found:
        print("No words found in the specified category.")
        
def sort_word_bank():
    word_bank = load_word_bank()
    if len(word_bank) ==0:
        print("\nThe word bank is empty.")
        return
    sorted_words = sorted(word_bank, key = lambda item: item["word"])
    print("\n---------- SORTED WORD BANK ----------")
    for item in sorted_words:
        print(item["word"], "-", item["category"])

def main_menu():
    while True:
        print("\n---------- MAIN MENU ----------")
        print("1. Play Game")
        print("2. View Word Bank")
        print("3. Add New Word")
        print("4. Search Word Bank")
        print("5. Filter Words by Category")
        print("6. Sort Word Bank")
        print("7. View Score History")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ")

        if choice == "1":
            play_game()
        elif choice == "2":
            display_word_bank()
        elif choice == "3":
            add_new_word()
        elif choice == "4":
            search_word()
        elif choice == "5":
            filter_by_category()
        elif choice == "6":
            sort_word_bank()
        elif choice == "7":
            display_score_history()
        elif choice == "8":
            print("\nThank you for playing!")
            break
        else:
            print("Invalid choice. Please try again.")
main_menu()