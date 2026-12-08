# Smart Password Generator

A desktop password generator built with Python, Tkinter, and Scikit-learn.

## Features
- Tkinter graphical user interface
- Name input: letters only, maximum 10 characters
- Number input: digits only, maximum 4 digits
- Symbol input: 1–2 symbols from `@#$%&*!?`
- Adjustable password length (8–16 characters)
- Decision Tree model predicts a simple Weak / Medium / Strong label
- Show / hide generated password
- Copy password to clipboard
- Session history and CSV history file

## Requirements
- Python 3.10 or newer
- scikit-learn

Tkinter is included with most standard Windows Python installations.

## Installation

Open a terminal in this project folder and run:

```bash
py -m pip install -r requirements.txt
```

## Run

```bash
py app.py
```

If your Windows setup uses the Python 3.14 launcher explicitly:

```bash
py -3.14 -m pip install -r requirements.txt
py -3.14 app.py
```

## Project files

- `app.py` — main application
- `requirements.txt` — Python package dependency list

## Note about password strength

The Decision Tree is trained on a small, illustrative dataset included in the source code. Its Weak / Medium / Strong result is an educational estimate, not a professional security audit. Avoid reusing generated passwords, and store important passwords in a trusted password manager.
