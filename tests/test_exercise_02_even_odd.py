from exercises.exercise_02_even_odd.app import is_even


def test_is_even_for_positive_and_negative_integers() -> None:
    assert is_even(4)
    assert not is_even(3)
    assert is_even(-2)
    assert not is_even(-3)


def test_zero_is_even() -> None:
    assert is_even(0)
