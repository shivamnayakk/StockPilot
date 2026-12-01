"""A simple command-line calculator."""

import math


def get_number(prompt: str) -> float:
    """Prompt until the user enters a finite number."""
    while True:
        value = input(prompt).strip()
        try:
            if not value:
                raise ValueError("Input cannot be empty.")

            number = float(value)
            if not math.isfinite(number):
                raise ValueError("Number must be finite.")
            return number
        except ValueError as error:
            print(f"Invalid input: {error}")


def get_operator() -> str:
    """Prompt until the user enters a supported operator."""
    while True:
        value = input("Enter operator (+, -, *, /): ").strip()
        try:
            if not value:
                raise ValueError("Operator cannot be empty.")
            if value not in ("+", "-", "*", "/"):
                raise ValueError("Please enter a valid operator.")
            return value
        except ValueError as error:
            print(f"Invalid input: {error}")


def calculate(first_number: float, operator: str, second_number: float) -> float:
    """Perform a calculation using one of the supported operators."""
    if operator == "+":
        return first_number + second_number
    if operator == "-":
        return first_number - second_number
    if operator == "*":
        return first_number * second_number
    if operator == "/":
        if second_number == 0:
            raise ValueError("Cannot divide by zero.")
        return first_number / second_number
    raise ValueError("Invalid mathematical operator.")


def main() -> None:
    """Run the calculator application."""
    first_number = get_number("Enter the first number: ")
    operator = get_operator()
    second_number = get_number("Enter the second number: ")

    try:
        result = calculate(first_number, operator, second_number)
    except ValueError as error:
        print(f"Calculation error: {error}")
        return

    print(f"Result: {result}")


if __name__ == "__main__":
    main()
            

    