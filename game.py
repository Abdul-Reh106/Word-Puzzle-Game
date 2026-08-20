class WordPuzzleGame:

    def __init__(self, word, hint):
        self.word = word.lower()
        self.hint = hint
        self.guessed_letters = []
        self.attempts = 6
        self.score = 0
        self.hint_used = False

    def display_pattern(self):
        pattern = ""
        for letter in self.word:
            if letter in self.guessed_letters:
                pattern += letter + " "
            else:
                pattern += "_ "
        return pattern.strip()

    def make_guess(self, guess):
        guess = guess.lower().strip()

        if len(guess) != 1:
            return "Please enter only one letter."

        if not guess.isalpha():
            return "Please enter a letter, not a number or symbol."

        if guess in self.guessed_letters:
            return "You already guessed that letter."

        self.guessed_letters.append(guess)

        if guess in self.word:
            self.score += 10
            if self.score > 100:
                self.score = 100
            return "Correct guess!"

        self.attempts -= 1
        self.score -= 5

        if self.score < 0:
            self.score = 0

        return "Wrong guess!"

    def is_word_complete(self):
        for letter in self.word:
            if letter not in self.guessed_letters:
                return False

        return True

    def use_hint(self):
        if self.hint_used:
            return "You have already used the hint."

        self.hint_used = True
        self.score -= 10

        if self.score < 0:
            self.score = 0
        return self.hint

    def is_game_over(self):
        return self.attempts <= 0 or self.is_word_complete()