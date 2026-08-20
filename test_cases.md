# Test Cases - Word Puzzle Game

## Test Case 1 - Correct Letter

**Test:** Enter a correct letter.

**Input:** A valid letter that exists in the selected word.

**Expected Result:** The letter should appear in the word pattern and the score should increase by 10.

**Actual Result:** Passed

**Status:** PASS


## Test Case 2 - Wrong Letter

**Test:** Enter a letter that is not present in the word.

**Input:** A valid letter that does not exist in the selected word.

**Expected Result:** Attempts should decrease by 1 and score should decrease by 5.

**Actual Result:** Passed

**Status:** PASS


## Test Case 3 - Invalid Input

**Test:** Enter a number instead of a letter.

**Input:** 123

**Expected Result:** An error message should be displayed and the attempt should not decrease.

**Actual Result:** Passed

**Status:** PASS


## Test Case 4 - Duplicate Guess

**Test:** Enter the same letter twice.

**Input:** The same valid letter entered two times.

**Expected Result:** The program should inform the player that the letter was already guessed. No additional attempt or score penalty should occur.

**Actual Result:** Passed

**Status:** PASS


## Test Case 5 - Use Hint

**Test:** Use the hint during a game.

**Input:** hint

**Expected Result:** The hint should be displayed and 10 points should be deducted from the score.

**Actual Result:** Passed

**Status:** PASS


## Test Case 6 - Add Duplicate Word

**Test:** Try to add a word that already exists in the word bank.

**Input:** An existing word such as python.

**Expected Result:** The program should reject the duplicate word.

**Actual Result:** Passed

**Status:** PASS


## Test Case 7 - Search Existing Word

**Test:** Search for a word that exists.

**Input:** python

**Expected Result:** The word, hint and category should be displayed.

**Actual Result:** Passed

**Status:** PASS


## Test Case 8 - Search Missing Word

**Test:** Search for a word that does not exist.

**Input:** apple

**Expected Result:** The program should display "Word not found."

**Actual Result:** Passed

**Status:** PASS


## Test Case 9 - Lose Game

**Test:** Use all available attempts without guessing the word.

**Input:** Six incorrect guesses.

**Expected Result:** The game should end, display "Game Over", and save the result as Lost with a score of 0.

**Actual Result:** Passed

**Status:** PASS


## Test Case 10 - Win Game

**Test:** Guess all letters of the selected word correctly.

**Input:** Correct letters.

**Expected Result:** The game should display a congratulations message, calculate the final score, and save the result as Won.

**Actual Result:** Passed

**Status:** PASS