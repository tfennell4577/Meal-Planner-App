"""Unit tests for interactive console input validation."""

import pytest

from validators import (
    get_valid_choice,
    get_valid_number,
    get_valid_sex
)

from constants import (
    ACTIVITY_LEVELS,
    GOAL_CHOICES,
    MACRO_METHOD_CHOICES
)


@pytest.mark.parametrize(
    "user_input, expected",
    [
        ("M", "M"),
        ("F", "F"),
        ("m", "M"),
        ("f", "F"),
        ("  m  ", "M"),
        ("  f  ", "F")
    ]
)
def test_get_valid_sex(monkeypatch: pytest.MonkeyPatch, user_input: str, expected: str) -> None:
    """Verify acceptance and normalization of valid sex input.

    Args:
        monkeypatch: Pytest fixture used to replace console input.
        user_input: Simulated console input.
        expected: Expected normalized sex value.
    """
    monkeypatch.setattr("builtins.input", lambda _: user_input)

    assert get_valid_sex() == expected


def test_get_valid_sex_retry(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify that invalid sex input is rejected until valid input is entered.

    Args:
        monkeypatch: Pytest fixture used to simulate sequential input.
    """
    responses = iter(["X", "", "male", "M"])

    monkeypatch.setattr("builtins.input", lambda _: next(responses))

    assert get_valid_sex() == "M"


def test_get_valid_sex_error_message(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str]
) -> None:
    """Verify that invalid sex input produces an error message.

    Args:
        monkeypatch: Pytest fixture used to simulate console input.
        capsys: Pytest fixture used to capture printed output.
    """
    responses = iter(["X", "M"])

    monkeypatch.setattr("builtins.input", lambda _: next(responses))

    assert get_valid_sex() == "M"

    captured = capsys.readouterr()

    assert "Invalid input" in captured.out


@pytest.mark.parametrize(
    "user_input, data_type, min_value, max_value, expected",
    [
        ("25", int, 18, 150, 25),
        ("18", int, 18, 150, 18),
        ("150", int, 18, 150, 150),
        ("70.5", float, 1, 100, 70.5),
        ("160.5", float, 1, 1000, 160.5),
        ("0", int, 0, 100, 0),
        (" 25 ", int, 18, 150, 25)
    ]
)
def test_get_valid_number(
    monkeypatch: pytest.MonkeyPatch,
    user_input: str,
    data_type: type[int] | type[float],
    min_value: int | float,
    max_value: int | float,
    expected: int | float
) -> None:
    """Verify numerical input parsing and inclusive range validation.

    Args:
        monkeypatch: Pytest fixture used to simulate console input.
        user_input: Simulated numerical input as a string.
        data_type: Numerical type used to parse the input.
        min_value: Minimum accepted value.
        max_value: Maximum accepted value.
        expected: Expected parsed numerical value.
    """
    monkeypatch.setattr("builtins.input", lambda _: user_input)

    result = get_valid_number("prompt", data_type, min_value, max_value)
    
    assert result == pytest.approx(expected)
    assert type(result) is data_type


def test_get_valid_number_retry(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify that invalid number input is rejected until valid input is entered.

    Args:
        monkeypatch: Pytest fixture used to simulate sequential input.
    """
    responses = iter(["abc", "17", "151", "25.5", "25"])

    monkeypatch.setattr("builtins.input", lambda _: next(responses))

    assert get_valid_number("prompt", int, 18, 150) == 25


def test_get_valid_number_non_finite(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify that non-finite numerical inputs are rejected.

    Args:
        monkeypatch: Pytest fixture used to simulate sequential input.
    """
    responses = iter(["nan", "inf", "-inf", "70.5"])

    monkeypatch.setattr("builtins.input", lambda _: next(responses))

    assert get_valid_number("prompt", float, 1, 100) == pytest.approx(70.5)


def test_get_valid_number_error_message(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str]
) -> None:
    """Verify that invalid number input produces an error message.

    Args:
        monkeypatch: Pytest fixture used to simulate console input.
        capsys: Pytest fixture used to capture printed output.
    """
    responses = iter(["abc", "25"])

    monkeypatch.setattr("builtins.input", lambda _: next(responses))
    
    assert get_valid_number("prompt", int, 18, 150) == 25
    
    captured = capsys.readouterr()
    
    assert "Please enter a number" in captured.out


@pytest.mark.parametrize(
    "category, choices, user_input, expected",
    [
        ("activity", ACTIVITY_LEVELS, "1", 1),
        ("activity", ACTIVITY_LEVELS, "5", 5),
        ("goal", GOAL_CHOICES, "1", 1),
        ("goal", GOAL_CHOICES, "3", 3),
        ("macro method", MACRO_METHOD_CHOICES, "1", 1),
        ("macro method", MACRO_METHOD_CHOICES, "2", 2)
    ]
)
def test_get_valid_choice(
    monkeypatch: pytest.MonkeyPatch,
    category: str, 
    choices: dict[int, str | dict[str, str | int | float]],
    user_input: str,
    expected: int
) -> None:
    """Verify valid menu selections across supported menu structures.

    Args:
        monkeypatch: Pytest fixture used to simulate console input.
        category: Key identifying the menu configuration.
        choices: Dictionary of available menu options.
        user_input: Simulated menu selection.
        expected: Expected integer option number.
    """
    monkeypatch.setattr("builtins.input", lambda _: user_input)

    assert get_valid_choice(category, choices) == expected


def test_get_valid_choice_retry(monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify that invalid choice input is rejected until valid input is entered.

    Args:
        monkeypatch: Pytest fixture used to simulate sequential input.
    """
    responses = iter(["abc", "0", "6", "2.5", "3"])

    monkeypatch.setattr("builtins.input", lambda _: next(responses))

    assert get_valid_choice("activity", ACTIVITY_LEVELS) == 3


def test_get_valid_choice_menu_output(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str]
) -> None:
    """Verify that the expected menu information is displayed.

    Args:
        monkeypatch: Pytest fixture used to simulate console input.
        capsys: Pytest fixture used to capture printed output.
    """
    monkeypatch.setattr("builtins.input", lambda _: "3")

    assert get_valid_choice("activity", ACTIVITY_LEVELS) == 3
    
    captured = capsys.readouterr()
    
    assert "How active are you?" in captured.out
    assert ACTIVITY_LEVELS[1]["label"] in captured.out