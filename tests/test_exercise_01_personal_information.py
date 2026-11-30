from exercises.exercise_01_personal_information.app import (
    format_personal_information,
)


def test_format_personal_information() -> None:
    assert format_personal_information("Ada", 36, "London") == (
        "My name is Ada. I am 36 years old and live in London."
    )
