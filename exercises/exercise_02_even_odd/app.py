"""" Exercise 2 """


def get_integer() -> int:

    """"
    Get a valid input from user
    """

    while True:

        value = input("Enter a number -:").strip()

        try:

            if not value:
                raise ValueError('Input cannot be empty.')

            number = int(value)
            return number 
        
        except ValueError :

            print("invalid input , PLEASE ENTER A VALID INTEGER")
    

def is_even(number: int) -> bool:
    """Return whether a number is divisible by two."""
    return number % 2 == 0


def check_even_odd(number: int) -> str:

    """ Check even or odd"""

    if is_even(number):
        return "Even"

    return "Odd"


def main() -> None:

    """
    Run the even / odd checker application"""

    number = get_integer()

    result = check_even_odd(number)

    print(f"The number {number} is {result}")




if __name__ == "__main__":
    main()