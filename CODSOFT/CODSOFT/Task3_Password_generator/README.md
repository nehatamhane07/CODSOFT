# Password Generator

A simple command-line password generator written in Python.

## ✅ Features
- Interactive prompts to configure password length and character sets
- Supports inclusion of:
  - Uppercase letters (A–Z)
  - Lowercase letters (a–z)
  - Digits (0–9)
  - Special characters (punctuation)
- Uses `random.SystemRandom` for improved randomness when available

## 🧰 Requirements
- Python 3.7+ (should work on any modern Python installation)

## ▶️ How to Run
From the project folder, run:

```bash
python password_generator.py
```

Then follow the prompts:
1. Enter the desired password length (positive integer)
2. Choose whether to include uppercase letters
3. Choose whether to include lowercase letters
4. Choose whether to include digits
5. Choose whether to include special characters

A password will be generated and printed to the console.

## ⚠️ Notes
- At least one character type must be selected; otherwise, the program will exit with an error message.
- The generated password is shown only once, so copy/save it if you need to keep it.

## 📦 File Structure
- `password_generator.py` — main script that generates passwords

---

Happy password generating! 🔐