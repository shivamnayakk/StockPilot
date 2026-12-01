from exercises.exercise_03_number_classifier.app import (
    classify_number,
    get_integer,
)


def test_classifies_positive_negative_and_zero() -> None:
    assert classify_number(2.5) == "positive"
    assert classify_number(-0.5) == "negative"
    assert classify_number(0) == "zero"


def test_get_integer_retries_after_invalid_input(monkeypatch, capsys) -> None:
    responses = iter(["not an integer", "7"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(responses))

    assert get_integer() == 7
    assert "Invalid input." in capsys.readouterr().out
