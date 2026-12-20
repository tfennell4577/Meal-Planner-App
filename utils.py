"""Nutrition calculation helpers and unit conversions."""
import math

from constants import (
    CALORIES_PER_GRAM,
    INCHES_TO_CENTIMETERS,
    POUNDS_TO_KILOGRAMS
)


def calculate_macro_calories(macros: dict[str, float]) -> float:
    """Return total calories for a mapping of macronutrient grams.

    Args:
        macros: Dict of nutrient name to amount in grams.

    Returns:
        Total calories (kcal).

    Raises:
        KeyError: If a nutrient is missing from CALORIES_PER_GRAM.
    """
    total_calories = 0

    for nutrient, amount in macros.items():
        if (type(amount) not in (int, float) or not math.isfinite(amount) or amount < 0):
            raise ValueError(f"Invalid amount for {nutrient}.")
        
        total_calories += amount * CALORIES_PER_GRAM[nutrient]

    return total_calories


def inches_to_cm(height_in: float) -> float:
    """Convert inches to centimeters.

    Args:
        height_in: Height in inches.

    Returns:
        Equivalent height in centimeters.
    """
    return height_in * INCHES_TO_CENTIMETERS


def pounds_to_kg(weight_lb: float) -> float:
    """Convert pounds to kilograms.
    
    Args:
        weight_lb: Weight in pounds.

    Returns:
        Equivalent weight in kilograms.
    """
    return weight_lb * POUNDS_TO_KILOGRAMS