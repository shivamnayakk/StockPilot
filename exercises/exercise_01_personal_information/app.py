"""Collect and display basic personal information."""


def format_personal_information(name: str, age: int, city: str) -> str:
    """Return a concise sentence describing a person."""
    return f"My name is {name}. I am {age} years old and live in {city}."


def main() -> None:
    name = input("What is your name? ").strip()
    age = int(input("How old are you? "))
    city = input("Which city do you live in? ").strip()
    print(format_personal_information(name, age, city))


if __name__ == "__main__":
    main()
