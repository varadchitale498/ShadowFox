import random
import string

HANGMAN_PICS = [
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
"""
]

# Word + hint pairs
WORDS = [
    ("python", "Popular programming language"),
    ("variable", "Named storage for data"),
    ("function", "Reusable block of code"),
    ("hangman", "Classic letter-guessing game"),
    ("algorithm", "Step-by-step problem-solving method"),
    ("computer", "Electronic device for computation"),
    ("database", "Structured data storage"),
    ("package", "Distributable collection of modules"),
    ("iterator", "Object that yields items one by one"),
    ("recursion", "Function calling itself"),
    ("thread", "Lightweight unit of execution"),
    ("process", "Program instance in execution"),
    ("network", "Connected systems communicating"),
    ("compile", "Translate source to executable form"),
    ("binary", "Base-2 representation"),
    ("string", "Sequence of characters"),
    ("integer", "Whole number data type"),
    ("boolean", "True/False value"),
    ("list", "Ordered, mutable sequence"),
    ("tuple", "Ordered, immutable sequence"),
    ("dictionary", "Key-value mapping"),
    ("queue", "FIFO data structure"),
    ("stack", "LIFO data structure"),
    ("pointer", "Holds a memory address conceptually"),
    ("module", "File containing Python definitions"),
]

MAX_ATTEMPTS = len(HANGMAN_PICS) - 1  

def choose_word_with_hint(pairs):
    
    return random.choice(pairs)  

def display_state(secret_word, correct_letters, missed_letters, hint=None):
    attempts_used = len(missed_letters)
    print(HANGMAN_PICS[attempts_used])
    if hint is not None and attempts_used == 0:
        print(f"Hint: {hint}")  
    if missed_letters:
        print(f"Missed: {' '.join(sorted(missed_letters))}")
    else:
        print("Missed: -")
    revealed = [ch if ch in correct_letters else '_' for ch in secret_word]
    print("Word:  " + ' '.join(revealed))

def get_valid_guess(already_guessed):
    while True:
        guess = input("Guess a letter (or type 'hint' to re-show): ").strip().lower()
        if guess == "hint":
            return guess
        if len(guess) != 1 or guess not in string.ascii_lowercase:
            print("Enter a single letter (a-z), or 'hint'.")
            continue
        if guess in already_guessed:
            print("You already guessed that letter. Try another.")
            continue
        return guess

def is_word_revealed(secret_word, correct_letters):
    return all(ch in correct_letters for ch in secret_word)

def play_one_game():
    secret_word, hint = choose_word_with_hint(WORDS)  
    correct_letters = set()
    missed_letters = set()
    show_hint_next = True  

    while True:
        display_state(secret_word, correct_letters, missed_letters, hint if show_hint_next else None)
        show_hint_next = False

        if is_word_revealed(secret_word, correct_letters):
            print(f"You win! The word was: {secret_word}")
            break
        if len(missed_letters) >= MAX_ATTEMPTS:
            print(f"You lose! The word was: {secret_word}")
            break

        guess = get_valid_guess(correct_letters.union(missed_letters))

        if guess == "hint":
            
            show_hint_next = True
            continue

        if guess in secret_word:
            correct_letters.add(guess)  
        else:
            missed_letters.add(guess)   

def ask_play_again():
    while true := input("Play again? (y/n): ").strip().lower():
        if true in ("y", "yes"):
            return True
        if true in ("n", "no"):
            return False
        print("Please enter y or n.")

def main():
    print("----- Hangman (Python) -----")
    while True:
        play_one_game()
        if not ask_play_again():
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
