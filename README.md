# 🎯 Hangman Game — CodeAlpha Python Internship | Task 1

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Task](https://img.shields.io/badge/Task-1%20of%204-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![CodeAlpha](https://img.shields.io/badge/Internship-CodeAlpha-purple)

A classic text-based **Hangman Game** built with pure Python. The player guesses a hidden word one letter at a time before the hangman is fully drawn — with a maximum of 6 incorrect guesses allowed.

---

## 📸 Demo

```
       -----
       |   |
       O   |
      /|\  |
      / \  |
           |
    =========

  Word :  p y t h o n
  Wrong guesses left: 0
  Letters tried : a, b, c, e, i, n, o, p, t, y, h
```

---

## ✨ Features

- 🎨 **7-stage ASCII art gallows** — visually updates with every wrong guess
- 📝 **5 predefined words** randomly selected each round
- 🔒 **Input validation** — rejects non-letter input and already-guessed letters
- 🔁 **Replay option** — play again without restarting the script
- 🏆 **Win / lose detection** with final word reveal
- 💡 Tracks all letters tried so far per round

---

## 🧠 Concepts Used

| Concept | Usage |
|---|---|
| `random` module | Randomly selecting a word each game |
| `while` loop | Main game loop until win or max wrong guesses |
| `if-else` statements | Checking guesses, validating input |
| `strings` | Comparing guessed letters to the secret word |
| `lists` | Tracking `display_word` and the hangman stages |
| `sets` | Storing already-guessed letters efficiently |
| Functions | Modular design with `play_hangman()`, `get_valid_letter()`, etc. |

---

## 📁 Project Structure

```
CodeAlpha_HangmanGame/
│
├── task1_hangman.py    # Main game script
└── README.md           # Project documentation
```

---

## 🚀 How to Run

### Prerequisites
- Python 3.8 or higher
- No external libraries required — uses only the Python standard library

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/Muhammad-Haseeb2/CodeAlpha_HangmanGame.git

# 2. Navigate into the project folder
cd CodeAlpha_HangmanGame

# 3. Run the game
python task1_hangman.py
```

---

## 🎮 How to Play

1. Run the script — the game picks a secret word randomly.
2. You will see blank underscores representing each letter of the word.
3. Type **one letter** and press `Enter` to guess.
4. If the letter is in the word → it gets revealed in the correct position(s).
5. If the letter is **not** in the word → the hangman drawing progresses.
6. You have **6 incorrect guesses** before the game ends.
7. Win by revealing all letters before the hangman is complete!

---

## 🗂️ Word Bank

The game uses 5 carefully chosen words:

```python
WORD_LIST = ["python", "rocket", "jungle", "breeze", "castle"]
```

---

## 📌 Sample Gameplay

```
=============================================
       W E L C O M E   T O   H A N G M A N
=============================================
  The word has 6 letters. Good luck!

       -----
       |   |
           |
           |
           |
           |
    =========

  Word :  _ _ _ _ _ _
  Wrong guesses left: 6

  Guess a letter: p
  ✔  'p' is in the word!

  Word :  p _ _ _ _ _
```

---

## 👤 Author

**Muhammad Haseeb** — CodeAlpha Python Programming Intern

- 🌐 GitHub: [github.com/Muhammad-Haseeb2](https://github.com/Muhammad-Haseeb2)
- 💼 LinkedIn: [linkedin.com/in/muhammad-haseeb-hsb](https://linkedin.com/in/muhammad-haseeb-hsb)

---

## 🏢 About CodeAlpha

[CodeAlpha](https://www.codealpha.tech) is a leading software development company offering hands-on internship programs in Python, Web Development, AI, and more.

---

## 📄 License

This project is developed as part of the **CodeAlpha Python Programming Internship**.  
Free to use for educational purposes.
