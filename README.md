# Word Puzzle Game

## Project Title

Word Puzzle Game

## Problem Statement

The Word Puzzle Game is a Python-based word guessing game where the player tries to guess a randomly selected word from a word bank.

The game provides a pattern of the hidden word, allows the player to make guesses, provides hints when requested, keeps track of attempts and scores, and stores previous game results.

The application also allows the user to manage the word bank by adding, searching, filtering, and sorting words.

## Objective

The main objective of this project is to develop a simple and functional Python application while demonstrating fundamental Python programming concepts such as:

- Functions
- Modular programming
- Lists and dictionaries
- Conditional statements
- Loops
- Input validation
- Exception handling
- File handling
- JSON data storage
- Object-oriented programming
- Searching
- Filtering
- Sorting
- Data persistence

## Features

### Gameplay

- Randomly selects a word from the word bank.
- Displays the hidden word as a pattern.
- Allows the player to guess letters.
- Keeps track of remaining attempts.
- Prevents duplicate guesses.
- Provides hints when requested.
- Calculates the player's score.
- Displays win and loss results.

### Scoring System

- Correct letter: +10 points
- Wrong letter: -5 points
- Hint: -10 points
- Completing the word: +20 bonus points
- Minimum score: 0
- Maximum score: 100
- Losing the game results in a score of 0.

### Word Bank Management

- View all words in the word bank.
- Add new words.
- Prevent duplicate words.
- Validate word input.
- Search for a specific word.
- Filter words by category.
- Sort words alphabetically.

### Score History

- Saves completed games to a JSON file.
- Stores the selected word, score, result, and number of attempts used.
- Allows previous game results to be viewed.

## Technologies Used

- Python 3
- JSON
- Object-Oriented Programming
- File Handling

No external Python libraries are required.

## Installation and Setup

### Requirements

Python 3 must be installed on the system.

### Setup

1. Download or copy the project folder.
2. Make sure Python 3 is installed.
3. Open a terminal or command prompt.
4. Navigate to the project directory.

Example:

```bash
cd WordPuzzleGame