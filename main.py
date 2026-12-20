"""Console entry point that collects user info and prints calorie and macro targets."""

import math

from calculator import User

from constants import (
    ACTIVITY_LEVELS,
    GOAL_CHOICES,
    MACRO_METHOD_CHOICES,
    MAX_AGE,
    MAX_HEIGHT_IN,
    MAX_WEIGHT_LB,
    MIN_AGE,
    MIN_HEIGHT_IN,
    MIN_WEIGHT_LB
)

from utils import (
    calculate_macro_calories,
    inches_to_cm,
    pounds_to_kg
)

from validators import (
    get_valid_choice,
    get_valid_number,
    get_valid_sex
)


def user_info() -> tuple[int, str, float, float, int, int]:
    """Prompt for the user's details and normalize them to metric units.

    Height and weight are entered in inches and pounds, then converted.

    Returns:
        Tuple of (age in years, sex as 'M' or 'F', height in cm, weight in kg,
        activity level choice number, goal choice number), in the argument
        order expected by User.
    """
    age = get_valid_number("How old are you? ", int, MIN_AGE, MAX_AGE) 
    sex = get_valid_sex()
    height_in = get_valid_number("What is your height (in inches)? ", float, MIN_HEIGHT_IN, MAX_HEIGHT_IN)
    weight_lb = get_valid_number("How much do you weigh (in pounds)? ", float, MIN_WEIGHT_LB, MAX_WEIGHT_LB)
    activity_level = get_valid_choice("activity", ACTIVITY_LEVELS)
    goal = get_valid_choice("goal", GOAL_CHOICES)
    
    height_cm = inches_to_cm(height_in)
    weight_kg = pounds_to_kg(weight_lb)
    return age, sex, height_cm, weight_kg, activity_level, goal


if __name__ == "__main__":
    test_person = User(*user_info())
    test_bmr = test_person.calculate_bmr()
    test_tdee = test_person.calculate_tdee()
    test_target_calories = test_person.calculate_target_calories()

    macro_method = get_valid_choice("macro method", MACRO_METHOD_CHOICES)
    if macro_method == 1:
        test_macros = test_person.calculate_percentage_macros()
    else:
        test_macros = test_person.calculate_weight_based_macros()

    print(f"\nYour Basal Metabolic Rate (BMR) is {test_bmr:.2f} calories a day.")
    print(f"Your Total Daily Energy Expenditure (TDEE) is {test_tdee:.2f} calories a day.")
    print(f"Your daily calorie target is {test_target_calories:.2f} calories a day.")
    print("\nYour daily macronutrient targets are:")
    for nutrient, amount in test_macros.items():
        print(f"{nutrient.capitalize()}: {amount:.2f} g")

    print(
        "\nCalories match:", 
        math.isclose(
            calculate_macro_calories(test_macros), test_target_calories
        )
    )