"""Determine whether an integer is even or odd."""


def is_even(number: int) -> bool:
    """Return whether ``number`` is divisible by two."""
    return number % 2 == 0


def main() -> None:
    number = int(input("Enter an integer: "))
    result = "even" if is_even(number) else "odd"
    print(f"{number} is {result}.")


if __name__ == "__main__":
    main()
