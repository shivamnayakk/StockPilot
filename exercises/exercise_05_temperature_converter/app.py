"""Convert temperatures between Celsius, Fahrenheit, and Kelvin."""

import math


def get_temp(prompt: str) -> float:
    """Prompt until the user enters a finite number."""
    while True:
        value = input(prompt).strip()
        try:
            if not value:
                raise ValueError("Temperature cannot be empty.")

            temperature = float(value)
            if not math.isfinite(temperature):
                raise ValueError("Temperature must be a finite number.")
            return temperature
        except ValueError as error:
            print(f"Invalid input: {error}")


def get_unit(prompt: str) -> str:
    """Prompt until the user enters C, F, or K."""
    while True:
        unit = input(prompt).strip().upper()
        if unit in ("C", "F", "K"):
            return unit
        print("Invalid unit. Please enter C, F, or K.")


def convert_temperature(
    temperature: float,
    from_unit: str,
    to_unit: str,
) -> float:
    """Convert a finite temperature between C, F, and K."""
    if not math.isfinite(temperature):
        raise ValueError("Temperature must be a finite number.")

    from_unit = from_unit.strip().upper()
    to_unit = to_unit.strip().upper()
    valid_units = ("C", "F", "K")
    if from_unit not in valid_units or to_unit not in valid_units:
        raise ValueError("Units must be C, F, or K.")

    if from_unit == "C":
        celsius = temperature
    elif from_unit == "F":
        celsius = (temperature - 32) * 5 / 9
    else:
        celsius = temperature - 273.15

    if to_unit == "C":
        result = celsius
    elif to_unit == "F":
        result = celsius * 9 / 5 + 32
    else:
        result = celsius + 273.15

    if not math.isfinite(result):
        raise ValueError("Converted temperature is outside the supported range.")
    return result


def main() -> None:
    """Run the temperature converter."""
    temperature = get_temp("Enter the temperature: ")
    from_unit = get_unit("Convert from (C/F/K): ")
    to_unit = get_unit("Convert to (C/F/K): ")

    try:
        result = convert_temperature(temperature, from_unit, to_unit)
    except ValueError as error:
        print(f"Conversion error: {error}")
        return

    print(f"{temperature:g}°{from_unit} = {result:.2f}°{to_unit}")


if __name__ == "__main__":
    main()
