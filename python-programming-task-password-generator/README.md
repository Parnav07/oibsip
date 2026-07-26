# Task 3 - Random Password Generator

A secure command-line password generator using Python's `secrets` module.

## Features

- Enforces a minimum length of 8 characters.
- Lets users include uppercase, lowercase, numbers, and symbols.
- Requires at least two character types.
- Guarantees at least one character from each selected type.
- Can exclude ambiguous characters such as `0`, `O`, `l`, and `1`.
- Shows a Weak, Medium, or Strong strength label.
- Displays the last five generated passwords for the current session only.

## Run

```bash
python password_generator.py
```

## Security Note

The program uses `secrets`, which is appropriate for password generation. Password history is not saved to disk.
