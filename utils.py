from constants import (
    CALORIES_PER_GRAM,
    INCHES_TO_CENTIMETERS,
    POUNDS_TO_KILOGRAMS
)

def calculate_macro_calories(macros):
    total_calories = 0

    for nutrient, amount in macros.items():
        total_calories += amount * CALORIES_PER_GRAM[nutrient]

    return total_calories

def inches_to_cm(height_in):
    return height_in * INCHES_TO_CENTIMETERS

def pounds_to_kg(weight_lb):
    return weight_lb * POUNDS_TO_KILOGRAMS