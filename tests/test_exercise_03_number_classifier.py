from exercises.exercise_03_number_classifier.app import classify_number


def test_classifies_positive_negative_and_zero() -> None:
    assert classify_number(2.5) == "positive"
    assert classify_number(-0.5) == "negative"
    assert classify_number(0) == "zero"
