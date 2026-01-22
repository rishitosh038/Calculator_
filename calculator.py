
# -------------------------------
# Calculator Functions
# -------------------------------

def add(a, b=0):
    """
    Returns the sum of two numbers.
    Default value of b is 0.
    """
    return a + b


def subtract(a, b=0):
    """
    Returns the difference of two numbers.
    Default value of b is 0.
    """
    return a - b


def multiply(a, b=1):
    """
    Returns the product of two numbers.
    Default value of b is 1.
    """
    return a * b


def divide(a, b):
    """
    Returns the division of two numbers.
    Handles division by zero.
    """
    if b == 0:
        return "❌ Error: Division by zero is not allowed."
    return a / b


# -------------------------------
# Display Menu
# -------------------------------

def show_menu():
    """
    Displays calculator menu options.
    """
    print("\nSimple Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")


# -------------------------------
# Main Program Logic
# -------------------------------

def main():
    """
    Main function to control program flow.
    """
    while True:
        show_menu()

        try:
            choice = int(input("Enter your choice (1-5): "))

            if choice == 5:
                print("Exiting calculator. Goodbye!")
                break

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == 1:
                print("Result:", add(num1, num2))
            elif choice == 2:
                print("Result:", subtract(num1, num2))
            elif choice == 3:
                print("Result:", multiply(num1, num2))
            elif choice == 4:
                print("Result:", divide(num1, num2))
            else:
                print("❌ Invalid choice. Please select 1 to 5.")

        except ValueError:
            print("❌ Invalid input. Please enter numeric values only.")


# -------------------------------
# Program Entry Point
# -------------------------------

if __name__ == "__main__":
    main()
