"""Classify a number as positive, negative, or zero."""

def get_integer() -> int:

    """ Check the input """

    while True:

        value = int(input("Enter the number - :"))

        try :

            if not value:

                return "Value cannot be empty"

            number = int(value)
            return number

        except valueError:

            print("Invalid input . Please enter a valid interger ")


def classify_number(number : int ) -> str:

    
    """
    Classify a number as positive, negative, or zero.
    """


    if number > 0:
        return "POSSITIVE"

    elif number < 0:
        return "NEGATIVE"
    
    else:
        return "ZERO"


def main() -> str:

    """
    Run the possitie / negative application
    """

    number = get_integer()

    result = classify_number(number)

    print(f"The number is {number} and it is {result}")

if __name__ == "__main__" :
    main()
