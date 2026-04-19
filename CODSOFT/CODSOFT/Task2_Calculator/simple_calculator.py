


def add(x, y):
    """Return the sum of x and y."""
    return x + y


def subtract(x, y):
    """Return the difference between x and y."""
    return x - y


def multiply(x, y):
    """Return the product of x and y."""
    return x * y


def divide(x, y):
    """Return the quotient of x divided by y.

    Raises:
        ZeroDivisionError: If y is 0.
    """
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return x / y


def main():
    # Get two numbers from the user. We use float() to allow decimal values.
    try:
        num1 = float(input("Enter the first number: ").strip())
        num2 = float(input("Enter the second number: ").strip())
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    # Display operation menu
    print("\nSelect an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter the operation number (1/2/3/4): ").strip()

    result = None
    try:
        if choice == "1":
            result = add(num1, num2)
        elif choice == "2":
            result = subtract(num1, num2)
        elif choice == "3":
            result = multiply(num1, num2)
        elif choice == "4":
            result = divide(num1, num2)
        else:
            print("Error: Invalid operation choice. Please enter 1, 2, 3, or 4.")
            return

        # If we reached here, a valid operation was performed.
        print(f"\nResult = {result}")
    except ZeroDivisionError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
