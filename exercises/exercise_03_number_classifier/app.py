"""Classify a number as positive, negative, or zero."""


def classify_number(number: float) -> str:
    """Return the sign category for ``number``."""
    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"


def main() -> None:
    number = float(input("Enter a number: "))
    print(f"The number is {classify_number(number)}.")


if __name__ == "__main__":
    main()
