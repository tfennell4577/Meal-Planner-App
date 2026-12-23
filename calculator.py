"""User model that computes BMR, TDEE, calorie targets, and macronutrient goals."""

import math

from constants import (
    ACTIVITY_LEVELS,
    CALORIES_PER_GRAM,
    FAT_PERCENTAGE,
    GOAL_CHOICES,
    MACRO_PERCENTAGES,
    MAX_AGE,
    MIN_AGE,
    PROTEIN_PER_KG
)

class User:
    """A person's profile, used to derive daily calorie and macro targets.

    Inputs are validated on construction. All energy values are in kcal per
    day and all macro amounts are in grams per day.

    Attributes:
        age: Age in years (18-150).
        sex: 'M' or 'F'.
        height_cm: Height in centimeters.
        weight_kg: Weight in kilograms.
        activity_level: Key into ACTIVITY_LEVELS.
        goal: Key into GOAL_CHOICES.
    """
    def __init__(
        self, 
        age: int, 
        sex: str, 
        height_cm: float, 
        weight_kg: float, 
        activity_level: int, 
        goal: int
    ) -> None:
        """Create a User and validate the inputs.

        Raises:
            ValueError: If any argument is invalid (see validate_user).
        """
        self.age = age
        self.sex = sex
        self.height_cm = height_cm
        self.weight_kg = weight_kg
        self.activity_level = activity_level
        self.goal = goal
        self.validate_user()


    def validate_user(self) -> None:
        """Check that every attribute is within its accepted range or set.

        Age must be an integer within MIN_AGE and MAX_AGE. Sex must
        be a supported BMR equation option ('M' or 'F'). Height and
        weight must be positive, finite numerical values.

        Activity level and fitness goal must be integer keys in
        their respective configuration dictionaries.

        Raises:
            ValueError: If any attribute has an invalid type,
                value, or range.
        """
        if type(self.age) is not int or not MIN_AGE <= self.age <= MAX_AGE:
            raise ValueError("Invalid age.")

        if self.sex not in ('M', 'F'):
            raise ValueError("Invalid sex.")

        if (
            type(self.height_cm) not in (int, float) or
            not math.isfinite(self.height_cm) or self.height_cm <= 0
        ):
            raise ValueError("Invalid height.")

        if (
            type(self.weight_kg) not in (int, float) or
            not math.isfinite(self.weight_kg) or self.weight_kg <= 0
        ):
            raise ValueError("Invalid weight.")

        if (
            type(self.activity_level) is not int or 
            self.activity_level not in ACTIVITY_LEVELS
        ):
            raise ValueError("Invalid activity level.")

        if (
            type(self.goal) is not int or 
            self.goal not in GOAL_CHOICES
        ):
            raise ValueError("Invalid fitness goal.")

    
    def calculate_bmr(self) -> float:
        """Return estimated basal metabolic rate using the Mifflin-St Jeor equation.

        Returns:
            Estimated basal metabolic rate in kcal/day.

        Raises:
            ValueError: If sex is unsupported or the calculated BMR
                is non-finite or non-positive.
        """
        bmr = (10 * self.weight_kg) + (6.25 * self.height_cm) - (5 * self.age)

        if self.sex == "M":
            bmr += 5
        elif self.sex == "F":
            bmr -= 161
        else:
            raise ValueError("Invalid sex.")

        if not math.isfinite(bmr) or bmr <= 0:
            raise ValueError("Invalid BMR.")

        return bmr


    def calculate_tdee(self) -> float:
        """Return estimated total daily energy expenditure in kcal/day.

        BMR is multiplied by the activity level's corresponding multiplier.

        Returns:
            Estimated total daily energy expenditure in kcal/day.

        Raises:
            ValueError: If the activity level or BMR is invalid.
        """
        base_bmr = self.calculate_bmr()

        if self.activity_level not in ACTIVITY_LEVELS:
            raise ValueError("Invalid activity level.")

        return base_bmr * ACTIVITY_LEVELS[self.activity_level]["multiplier"]


    def calculate_target_calories(self) -> float:
        """Return the daily calorie target in kcal/day.

        The fitness goal's calorie adjustment is applied to TDEE.

        Returns:
            Estimated daily calorie target in kcal/day.

        Raises:
            ValueError: If BMR, activity level, or fitness goal is
                invalid, or the calorie target is non-finite or
                non-positive.
        """
        base_tdee = self.calculate_tdee()

        if self.goal not in GOAL_CHOICES:
            raise ValueError("Invalid fitness goal.")

        target = base_tdee + GOAL_CHOICES[self.goal]['adjustment']
        if not math.isfinite(target) or target <= 0:
            raise ValueError("Invalid calorie target.")
        
        return target


    def calculate_percentage_macros(self) -> dict[str, float]:
        """Return daily macro targets using fixed calorie percentages.

        Returns:
            Dictionary mapping macronutrient names to grams per day,
            distributed according to MACRO_PERCENTAGES.

        Raises:
            ValueError: If the daily calorie target cannot be
                calculated successfully due to invalid profile data
                or an invalid calculated energy value.
        """
        target_calories = self.calculate_target_calories()
     
        return {
            nutrient: target_calories * percentage / CALORIES_PER_GRAM[nutrient] 
            for nutrient, percentage in MACRO_PERCENTAGES.items()
        }


    def calculate_weight_based_macros(self) -> dict[str, float]:
        """Return daily macro targets based on body weight.

        Protein is determined per kilogram of body weight, fat is
        allocated a percentage of target calories, and carbohydrates
        fill the remaining calories.

        Returns:
            Dictionary mapping macronutrient names to grams per day.

        Raises:
            ValueError: If the calorie target is invalid or the
                combined protein and fat requirements exceed the
                daily calorie target.
        """
        target_calories = self.calculate_target_calories()
        fat = target_calories * FAT_PERCENTAGE / CALORIES_PER_GRAM["fat"]
        protein = self.weight_kg * PROTEIN_PER_KG
        
        remaining_calories = target_calories - (
            protein * CALORIES_PER_GRAM["protein"] + fat * CALORIES_PER_GRAM["fat"]
        )
        if remaining_calories < 0:
            raise ValueError("Protein and fat exceed the daily calorie target.")

        carbs = remaining_calories / CALORIES_PER_GRAM["carbs"]

        return {
            "carbs": carbs,
            "fat": fat,
            "protein": protein
        }