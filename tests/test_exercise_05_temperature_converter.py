import pytest

from exercises.exercise_05_temperature_converter.app import (
    convert_temperature,
    get_temp,
    get_unit,
)


@pytest.mark.parametrize(
    ("temperature", "from_unit", "to_unit", "expected"),
    [
        (0, "C", "F", 32),
        (212, "F", "C", 100),
        (100, "C", "K", 373.15),
        (273.15, "K", "C", 0),
        (32, "F", "K", 273.15),
    ],
)
def test_convert_temperature(
    temperature, from_unit, to_unit, expected
) -> None:
    assert convert_temperature(temperature, from_unit, to_unit) == pytest.approx(
        expected
    )


def test_convert_temperature_rejects_invalid_units() -> None:
    with pytest.raises(ValueError, match="Units must be C, F, or K"):
        convert_temperature(25, "X", "C")


def test_get_temp_retries_until_finite_number(monkeypatch, capsys) -> None:
    responses = iter(["", "nan", "21.5"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(responses))

    assert get_temp("Temperature: ") == 21.5
    output = capsys.readouterr().out
    assert "Temperature cannot be empty." in output
    assert "Temperature must be a finite number." in output


def test_get_unit_retries_and_normalizes_input(monkeypatch, capsys) -> None:
    responses = iter(["x", " k "])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(responses))

    assert get_unit("Unit: ") == "K"
    assert "Invalid unit." in capsys.readouterr().out
