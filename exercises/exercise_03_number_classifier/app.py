"""Classify a number as positive, negative, or zero."""

def get_integer() -> int:
    """Prompt until the user enters a valid integer."""
    while True:
        value = input("Enter the number: ").strip()
        try:
            if not value:
                raise ValueError("Input cannot be empty.")
            return int(value)
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def classify_number(number : int ) -> str:

    
    """
    Classify a number as positive, negative, or zero.
    """


    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"


def main() -> None:

    """
    Run the possitie / negative application
    """

    number = get_integer()

    result = classify_number(number)

    print(f"The number is {number} and it is {result}")

if __name__ == "__main__" :
    main()
