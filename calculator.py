import math

from constants import (
    ACTIVITY_LEVELS,
    CALORIES_PER_GRAM,
    FAT_PERCENTAGE,
    GOAL_CHOICES,
    MACRO_PERCENTAGES,
    PROTEIN_PER_KG
)

class User:
    def __init__(self, age, sex, height_cm, weight_kg, activity_level, goal):
        self.age = age
        self.sex = sex
        self.height_cm = height_cm
        self.weight_kg = weight_kg
        self.activity_level = activity_level
        self.goal = goal
        self.validate_user()

    def validate_user(self):
        if type(self.age) is not int or not 18 <= self.age <= 150:
            raise ValueError("Error: Invalid age\n")

        if self.sex not in ('M', 'F'):
            raise ValueError("Error: Invalid sex.\n")

        if not math.isfinite(self.height_cm) or self.height_cm <= 0:
            raise ValueError("Error: Invalid height\n")

        if not math.isfinite(self.weight_kg) or self.weight_kg <= 0:
            raise ValueError("Error: Invalid weight\n")

        if type(self.activity_level) is not int or self.activity_level not in ACTIVITY_LEVELS:
            raise ValueError("Error: Invalid activity level.\n")

        if self.goal not in GOAL_CHOICES:
            raise ValueError("Error: Invalid fitness goal.\n")
    
    def calculate_bmr(self):
        bmr = (10 * self.weight_kg) + (6.25 * self.height_cm) - (5 * self.age)

        if self.sex == "M":
            return bmr + 5
        elif self.sex == "F":
            return bmr - 161
        else:
            raise ValueError("Sex must be 'M' or 'F'.\n")

    def calculate_tdee(self):
        base_bmr = self.calculate_bmr()

        if self.activity_level not in ACTIVITY_LEVELS:
            raise ValueError("Error: Invalid activity level.\n")

        return base_bmr * ACTIVITY_LEVELS[self.activity_level]["multiplier"]

    def calculate_target_calories(self):
        base_tdee = self.calculate_tdee()

        if self.goal not in GOAL_CHOICES:
            raise ValueError("Error: Invalid fitness goal.\n")

        target = base_tdee + GOAL_CHOICES[self.goal]['adjustment']
        if not math.isfinite(target) or target <= 0:
            raise ValueError("Error: Invalid calorie target.\n")
        
        return target

    def calculate_macros(self):
        target_calories = self.calculate_target_calories()
     
        return {
            nutrient: target_calories * percentage / CALORIES_PER_GRAM[nutrient] 
            for nutrient, percentage in MACRO_PERCENTAGES.items()
        }

    def calculate_personalized_macros(self):
        target_calories = self.calculate_target_calories()
        fat = target_calories * FAT_PERCENTAGE / CALORIES_PER_GRAM["fat"]
        protein = self.weight_kg * PROTEIN_PER_KG
        
        remaining_calories = target_calories - (
            protein * CALORIES_PER_GRAM["protein"] + fat * CALORIES_PER_GRAM["fat"]
        )
        if remaining_calories < 0:
            raise ValueError("Error: Protein and fat exceed the daily calorie target.\n")

        carbs = remaining_calories / CALORIES_PER_GRAM["carbs"]

        return {
            "carbs": carbs,
            "fat": fat,
            "protein": protein
        }
    