"""Unit tests for nutrition utilities and unit conversions."""

import pytest

from utils import (
    calculate_macro_calories,
    inches_to_cm,
    pounds_to_kg
)


@pytest.mark.parametrize(
    "macros, expected",
    [
        ({"carbs": 100}, 400),
        ({"fat": 100}, 900),
        ({"protein": 100}, 400),
        ({"carbs": 250, "fat": 80, "protein": 150}, 2320),
        ({"carbs": 0, "fat": 0, "protein": 0}, 0),
        ({}, 0),
        ({"protein": 12.5, "fat": 5.5}, 99.5)
    ]
)
def test_calculate_macro_calories(macros: dict[str, float], expected: float) -> None:
    """Verify macronutrient energy calculations across multiple inputs.

    Args:
        macros: Macronutrient amounts in grams.
        expected: Expected total energy in kcal.
    """
    assert calculate_macro_calories(macros) == pytest.approx(expected)


@pytest.mark.parametrize(
    "height_in, expected",
    [
        (70, 177.8),
        (1, 2.54),
        (0, 0),
        (12, 30.48),
        (72.5, 184.15)
    ]
)
def test_inches_to_cm(height_in: int | float, expected: float) -> None:
    """Verify that inches are correctly converted to centimeters.

    Args:
        height_in: Height in inches.
        expected: Expected height in centimeters.
    """
    assert inches_to_cm(height_in) == pytest.approx(expected)


@pytest.mark.parametrize(
    "weight_lb, expected",
    [
        (160, 72.5747792),
        (1, 0.45359237),
        (0, 0),
        (200, 90.718474),
        (150.5, 68.265651685)
    ]
)
def test_pounds_to_kg(weight_lb: int | float, expected: float) -> None:
    """Verify that pounds are correctly converted to kilograms.

    Args:
        weight_lb: Weight in pounds.
        expected: Expected weight in kilograms.
    """
    assert pounds_to_kg(weight_lb) == pytest.approx(expected)


@pytest.mark.parametrize(
    "macros",
    [
        {"protein": -10},
        {"fat": -5},
        {"carbs": float("nan")},
        {"protein": float("inf")},
        {"protein": "100"},
        {"fat": None},
        {"carbs": True}
    ]
)
def test_invalid_macro_amounts(macros: dict[str, float | str | None | bool]) -> None:
    """Verify that invalid macronutrient amounts are rejected.

    Args:
        macros: Dictionary containing an invalid nutrient amount.
    """
    with pytest.raises(ValueError):
        calculate_macro_calories(macros)

def test_invalid_macronutrient() -> None:
    """Verify that unsupported macronutrient names raise KeyError."""
    with pytest.raises(KeyError):
        calculate_macro_calories({"unknown": 100})