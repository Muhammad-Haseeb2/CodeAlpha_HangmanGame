# ============================================================
#  TASK 1: Hangman Game
#  CodeAlpha Python Internship
# ============================================================

import random

# ── Hangman ASCII art stages (0 = full life, 6 = dead) ──────
HANGMAN_STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """,
]

# ── Word bank ────────────────────────────────────────────────
WORD_LIST = ["python", "rocket", "jungle", "breeze", "castle"]

MAX_WRONG = 6


def display_state(wrong_guesses: int, display_word: list, guessed: set) -> None:
    """Print the current hangman figure, word, and guessed letters."""
    print(HANGMAN_STAGES[wrong_guesses])
    print("  Word : ", " ".join(display_word))
    print("  Wrong guesses left:", MAX_WRONG - wrong_guesses)
    if guessed:
        print("  Letters tried :", ", ".join(sorted(guessed)))
    print()


def get_valid_letter(guessed: set) -> str:
    """Prompt the player until a valid, new letter is entered."""
    while True:
        guess = input("  Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("  ⚠  Please enter a single letter (a-z).")
        elif guess in guessed:
            print(f"  ⚠  You already tried '{guess}'. Pick another.")
        else:
            return guess


def play_hangman() -> None:
    """Run one full round of Hangman."""
    secret = random.choice(WORD_LIST)
    display_word = ["_"] * len(secret)   # e.g. ['_', '_', '_', '_', '_', '_']
    guessed: set = set()
    wrong = 0

    print("\n" + "=" * 45)
    print("       W E L C O M E   T O   H A N G M A N")
    print("=" * 45)
    print(f"  The word has {len(secret)} letters. Good luck!\n")

    while wrong < MAX_WRONG and "_" in display_word:
        display_state(wrong, display_word, guessed)
        letter = get_valid_letter(guessed)
        guessed.add(letter)

        if letter in secret:
            # Reveal every position where this letter appears
            for i, ch in enumerate(secret):
                if ch == letter:
                    display_word[i] = letter
            print(f"  ✔  '{letter}' is in the word!\n")
        else:
            wrong += 1
            print(f"  ✘  '{letter}' is NOT in the word. "
                  f"({MAX_WRONG - wrong} chances left)\n")

    # ── End-of-game summary ──────────────────────────────────
    display_state(wrong, display_word, guessed)
    if "_" not in display_word:
        print("  🎉  You WON! The word was:", secret.upper())
    else:
        print("  💀  Game over! The word was:", secret.upper())
    print("=" * 45)


def main() -> None:
    while True:
        play_hangman()
        again = input("\n  Play again? (y/n): ").strip().lower()
        if again != "y":
            print("\n  Thanks for playing! Goodbye 👋\n")
            break


if __name__ == "__main__":
    main()
