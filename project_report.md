# Word Puzzle Game — Project Report

## 1. Introduction

The Word Puzzle Game is a console-based Python application developed to practice and demonstrate fundamental Python programming concepts.

In this game, the player has to guess a hidden word by entering letters. The game provides feedback for correct and incorrect guesses and allows the player to use hints when needed. A scoring system is included to make the game more interactive and challenging.

The project also uses a JSON file to store the word bank and another JSON file to maintain score history. This makes the project more practical by introducing file handling and data persistence along with basic Python programming concepts.

## 2. Objective

The main objective of this project is to develop a simple and interactive word-guessing game using Python while applying important programming concepts in a practical application.

The project aims to:

- Practice Python programming fundamentals.
- Implement functions, loops, conditional statements, and data structures.
- Use JSON files for storing and retrieving data.
- Implement a scoring system based on player performance.
- Handle invalid inputs and unexpected situations.
- Maintain a history of player scores.
- Organize the application into separate modules for better code structure.
- Develop a project that can be further expanded with additional features.

## 3. Features

The Word Puzzle Game includes the following features:

- **Word Guessing:** Players attempt to guess a hidden word one letter at a time.
- **Multiple Word Categories:** Words can be organized into different categories.
- **Hint System:** Players can request a hint when they are having difficulty guessing the word.
- **Scoring System:** Players receive points for correct guesses and lose points for incorrect guesses or using hints.
- **Completion Bonus:** Players receive additional points for successfully completing a word.
- **Score History:** The game stores previous scores for future reference.
- **Word Bank:** Words and their related information are stored in a JSON file.
- **Input Validation:** The game handles invalid and repeated inputs appropriately.
- **Game-Win/Lose Conditions:** The game determines whether the player successfully guesses the word or runs out of attempts.
- **Modular Structure:** Different parts of the project are organized into separate Python files to make the code easier to understand and maintain.

## 4. Technologies Used

The project was developed using the following technologies and tools:

| Technology / Tool | Purpose |
|---|---|
| **Python** | Main programming language used to develop the game |
| **JSON** | Used for storing the word bank and score history |
| **Python File Handling** | Used to read and write persistent data |
| **Python Modules** | Used to organize the project into separate components |
| **Git / GitHub** | Used for version control and project sharing |
| **VS Code** | Used as the development environment |

## 5. Project Structure

The project is divided into multiple files, with each file having a specific responsibility. This makes the code easier to understand, maintain, test, and modify.

```text
Word-Puzzle-Game/
│
├── main.py
├── game.py
├── word_bank.json
├── score_history.json
├── README.md
├── project_report.md
└── test_cases.md

## 6. How the Game Works

The game follows a simple sequence of steps:

1. The program starts by running `main.py`.
2. The player is presented with the available game options.
3. A word is selected from the word bank.
4. The selected word is hidden from the player and represented using blanks.
5. The player enters a letter as their guess.
6. The program checks whether the guessed letter is present in the hidden word.
7. If the guess is correct, the corresponding position of the letter is revealed and the player receives points.
8. If the guess is incorrect, points are deducted.
9. The player can use a hint if required, but using a hint results in a score deduction.
10. The game continues until the player either guesses the complete word or reaches the losing condition.
11. A bonus is awarded when the player successfully completes the word.
12. The final score is calculated and stored in the score history.
13. The player can then choose whether to continue playing or exit the game.

### Basic Game Flow

```text
Start
  │
Select Game Option
  │
Select a Word
  │
Display Hidden Word
  │
Enter Guess
  │
  ├── Correct ── Reveal Letter ── Add Score
  │
  └── Wrong ─── Deduct Score
  │
Need Hint?
  │
  ├── Yes ── Give Hint ── Deduct Score
  │
  └── No
  │
Word Complete?
  │
  ├── Yes ── Add Completion Bonus
  │
  └── No ─── Continue Guessing
  │
Save Score
  │
End / Play Again

## 7. Scoring System

The game uses a simple scoring system to reward correct guesses and successful completion while penalizing incorrect guesses and the use of hints.

| Action | Score |
|---|---:|
| Correct letter | +10 |
| Wrong letter | −5 |
| Use a hint | −10 |
| Complete the word | +20 bonus |

### Score Rules

- The player's score starts from **0**.
- A correct letter increases the score by **10 points**.
- An incorrect letter decreases the score by **5 points**.
- Using a hint decreases the score by **10 points**.
- Successfully completing the word gives the player an additional **20-point bonus**.
- The minimum possible score is **0**.
- The maximum score for a game is **100 points**.

The scoring system encourages players to make accurate guesses and complete the word with as few mistakes and hints as possible.

## 8. Testing

The application was tested using different test cases to verify that the game functions correctly and handles invalid inputs properly.

### Testing Areas

The following parts of the application were tested:

| Test Area | Expected Result | Status |
|---|---|---|
| Correct letter guess | Letter is revealed and score increases | Passed |
| Incorrect letter guess | Score is reduced | Passed |
| Repeated letter | Duplicate guess is handled appropriately | Passed |
| Invalid input | Invalid input is rejected without crashing the program | Passed |
| Hint system | Hint is displayed and the appropriate score is deducted | Passed |
| Word completion | Game recognizes when the complete word is guessed | Passed |
| Losing condition | Game ends when the player reaches the losing condition | Passed |
| Score calculation | Final score is calculated correctly | Passed |
| Score history | Score is saved successfully | Passed |
| Word bank | Words are loaded correctly from the JSON file | Passed |
| Add/search word functionality | Word data can be added or searched as intended | Passed |
| Missing JSON file | Program handles a missing data file appropriately | Passed |

Detailed test cases are documented separately in `test_cases.md`.

### Testing Result

The test cases were successfully completed, and the major functionality of the application was verified. The program was also checked for common input errors and file-related issues to ensure that it does not terminate unexpectedly during normal use.

## 9. Conclusion

The Word Puzzle Game successfully demonstrates the practical use of Python programming concepts in developing a complete console-based application.

Through this project, important concepts such as functions, loops, conditional statements, data structures, file handling, JSON, input validation, modular programming, and basic testing were applied in a practical scenario.

The project also demonstrates the importance of organizing code into separate modules and maintaining persistent data using external files.

Overall, the project provided practical experience in Python application development and created a strong foundation for developing more advanced projects in the future.