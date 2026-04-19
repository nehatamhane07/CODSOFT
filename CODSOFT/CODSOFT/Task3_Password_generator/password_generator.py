
import random
import string


def ask_yes_no(prompt: str) -> bool:
    """
    Ask the user a yes/no question and return True for yes, False for no.
    Repeats until a valid response is entered.
    """
    while True:
        choice = input(prompt).strip().lower()
        if choice in {"y", "yes"}:
            return True
        if choice in {"n", "no"}:
            return False
        print("Please enter Y/Yes or N/No.")


def get_password_length() -> int:
    """
    Prompt the user for the desired password length.
    Ensure length is a positive integer (>= 1).
    """
    while True:
        try:
            raw = input("Enter desired password length (positive integer): ").strip()
            length = int(raw)
            if length <= 0:
                raise ValueError("Length must be positive.")
            return length
        except ValueError as e:
            print(f"Invalid length: {e}. Please try again.")


def build_character_pool(
    use_upper: bool, use_lower: bool, use_digits: bool, use_special: bool
) -> str:
    """
    Build a combined string of characters to choose from based on user options.
    """
    pool = ""
    if use_upper:
        pool += string.ascii_uppercase
    if use_lower:
        pool += string.ascii_lowercase
    if use_digits:
        pool += string.digits
    if use_special:
        # Common safe special characters for passwords
        pool += string.punctuation
    return pool


def generate_password(length: int, pool: str) -> str:
    """
    Generate a random password of a given length from the provided character pool.
    Uses random.SystemRandom for cryptographic randomness when available.
    """
    if not pool:
        raise ValueError("Character pool is empty. Select at least one character type.")
    secure_rand = random.SystemRandom()
    return "".join(secure_rand.choice(pool) for _ in range(length))


def main() -> None:
    """
    Main program flow:
    1) Get requirements from user
    2) Build character pool
    3) Generate the password
    4) Print the result
    """
    print("=== Password Generator ===\n")

    # Get user input for length and which character sets to include.
    length = get_password_length()

    print("\nInclude the following character types?")
    use_upper = ask_yes_no("  Include uppercase letters (A-Z)? [Y/N]: ")
    use_lower = ask_yes_no("  Include lowercase letters (a-z)? [Y/N]: ")
    use_digits = ask_yes_no("  Include numbers (0-9)? [Y/N]: ")
    use_special = ask_yes_no("  Include special characters (!@#$...)? [Y/N]: ")

    # Validate selection and build character pool
    pool = build_character_pool(use_upper, use_lower, use_digits, use_special)
    if not pool:
        print("\nError: You must select at least one type of character.")
        return

    # Generate and display the password
    password = generate_password(length, pool)
    print("\nGenerated Password:")
    print(f"  {password}\n")
    print("Keep it safe! 🔐")


if __name__ == "__main__":
    main()