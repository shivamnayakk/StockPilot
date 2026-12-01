import pytest

from exercises.exercise_04_calculator.app import (
    calculate,
    get_number,
    get_operator,
)


def test_get_number_retries_until_input_is_finite(monkeypatch, capsys) -> None:
    responses = iter(["", "not a number", "inf", "2.5"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(responses))

    assert get_number("Number: ") == 2.5

    output = capsys.readouterr().out
    assert "Input cannot be empty." in output
    assert "could not convert string to float" in output
    assert "Number must be finite." in output


def test_get_operator_retries_until_operator_is_supported(
    monkeypatch, capsys
) -> None:
    responses = iter(["", "%", "*"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(responses))

    assert get_operator() == "*"

    output = capsys.readouterr().out
    assert "Operator cannot be empty." in output
    assert "Please enter a valid operator." in output


@pytest.mark.parametrize(
    ("first_number", "operator", "second_number", "expected"),
    [
        (8, "+", 3, 11),
        (8, "-", 3, 5),
        (8, "*", 3, 24),
        (8, "/", 2, 4),
    ],
)
def test_calculate(first_number, operator, second_number, expected) -> None:
    assert calculate(first_number, operator, second_number) == expected


def test_calculate_rejects_division_by_zero() -> None:
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculate(5, "/", 0)


def test_calculate_rejects_unknown_operator() -> None:
    with pytest.raises(ValueError, match="Invalid mathematical operator"):
        calculate(5, "%", 2)
