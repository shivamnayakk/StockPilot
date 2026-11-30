"""Exercise 1: personal information."""


def get_non_empty(prompt: str) -> str:
    """Keep prompting until the user enters non-whitespace text."""
    while True:
        value = input(prompt).strip()
        try:

            if not value:
                raise ValueError("Input cannot be empty .")
            if not value.replace(" " , "").isalpha():
                raise ValueError("Name must contain letters only")

            return value 

        except ValueError as error:
            print(error)


def get_valid_age() -> int:
    """Keep prompting until the user enters an age from 1 to 120."""
    while True:
        try:
            age = int(input("Enter your age (1-120): "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if 1 <= age <= 120:
            return age
        print("Age must be between 1 and 120.")


def format_personal_information(name: str, age: int, city: str) -> str:
    """Return a concise sentence describing a person."""
    return f"My name is {name}. I am {age} years old and live in {city}."


def display_personal_info(
    name: str,
    age: int,
    college: str,
    branch: str,
    career_goal: str,
) -> None:
    """Display the user's personal information."""
    print("\n--- Personal Information ---")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"College: {college}")
    print(f"Branch: {branch}")
    print(f"Career Goal: {career_goal}")


def main() -> None:
    name = get_non_empty("Enter your name: ")
    age = get_valid_age()
    college = get_non_empty("Enter your college name: ")
    branch = get_non_empty("Enter your branch: ")
    career_goal = get_non_empty("Enter your career goal: ")

    display_personal_info(name, age, college, branch, career_goal)


if __name__ == "__main__":
    main()
