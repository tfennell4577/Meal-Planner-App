"""Console entry point that collects user info and prints calorie and macro targets."""

import math

from calculator import User

from constants import(
    ACTIVITY_LEVELS,
    GOAL_CHOICES,
    MACRO_METHOD_CHOICES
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

def user_info() -> tuple:
    """Prompt for the user's details and normalize them to metric units.

    Height and weight are entered in inches and pounds, then converted.

    Returns:
        Tuple of (age in years, sex as 'M' or 'F', height in cm, weight in kg,
        activity level choice number, goal choice number), in the argument
        order expected by User.
    """
    age = get_valid_number("How old are you? ", int, 18, 150) 
    sex = get_valid_sex()
    height_in = get_valid_number("What is your height (in inches)? ", float, 0, 100)
    weight_lb = get_valid_number("How much do you weigh (in pounds)? ", float, 0, 1000)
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
        test_macros = test_person.calculate_macros()
    else:
        test_macros = test_person.calculate_personalized_macros()

    print(f"\nYour Basal Metabolic Rate (BMR) is {test_bmr:.2f} calories a day.")
    print(f"Your Total Daily Energy Expenditure (TDEE) is {test_tdee:.2f} calories a day.")
    print(f"Your daily calorie target is {test_target_calories:.2f} calories a day.")
    print("\nYour daily macronutrients targets are:")
    for nutrient, amount in test_macros.items():
        print(f"{nutrient.capitalize()}: {amount:.2f}g")

    print(
        "\nCalories match:", 
        math.isclose(
            calculate_macro_calories(test_macros), test_target_calories
        )
    )