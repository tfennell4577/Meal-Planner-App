import math

VALID_CHOICE_DATA = {
    "activity": {
        "question": "How active are you?",
        "prompt": "Enter the number that corresponds with your activity level: "
    },
    "goal": {
        "question": "What is your fitness goal?",
        "prompt": "Enter the number that corresponds with your activity level: "
    },
    "macro method": {
        "question": "Select your macro calculation method:",
        "prompt": "Enter the number that corresponds with your choice: "
    }
}

ACTIVITY_LEVELS = {
    1: {
        "label": "Inactive/rarely active (Little to no exercise)",
        "multiplier": 1.2
    },
    2: {
        "label": "Slightly active (Light exercise 1-3 days a week)",
        "multiplier": 1.375
    },
    3: {
        "label": "Active (Moderate exercise 3-5 days a week)",
        "multiplier": 1.55
    },
    4: {
        "label": "Very active (Hard exercise 6-7 days a week)",
        "multiplier": 1.725
    },
    5: {
        "label": "Extremely active (Very demanding exercise or physical work daily)\n",
        "multiplier": 1.9
    }
}

GOAL_CHOICES = {
    1: {
        "label": "Lose weight",
        "adjustment": -300
    },
    2: {
        "label": "Maintain weight",
        "adjustment": -300
    },
    3: {
        "label": "Gain weight (Lean bulk)\n",
        "adjustment": -300
    }
}

MACRO_METHOD_CHOICES = {
    1: "Percentage-based",
    2: "Body weight-based"
}

MACRO_PERCENTAGES = {
    "carbs": 0.45,
    "fat": 0.25,
    "protein": 0.3
}

CALORIES_PER_GRAM = {
    "carbs": 4,
    "fat": 9,
    "protein": 4
}

PROTEIN_PER_KG = 1.6
FAT_PERCENTAGE = 0.25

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


def get_valid_number(prompt, data_type, min_value, max_value):
    while True:
        try:
            value = data_type(input(prompt))
            if not math.isfinite(value) or not min_value <= value <= max_value:
                print("Please enter a valid number.\n")
                continue
            return value
        
        except ValueError:
            print("Please enter a valid number.\n")

def get_valid_sex():
    while True:
        sex = input("What sex are you? (Enter 'M' or 'F') ").strip().upper()

        if sex in ('M', 'F'):
            return sex

        print("Invalid input. Please enter 'M' or 'F'.\n")

def get_valid_choice(category, choices):
    while True:
        print(VALID_CHOICE_DATA[category]["question"])
        for number, choice in choices.items():
            if isinstance(choice, dict):
                print(f"{number}. {choice['label']}")
            else:
                print(f"{number}. {choice}")
    
        try:
            user_choice = int(input(VALID_CHOICE_DATA[category]["prompt"]))
            if user_choice not in choices:
                print("Please enter a valid number.\n")
                continue
            return user_choice
        except ValueError:
            print("Please enter a valid number.\n")

def calculate_macro_calories(macros):
    total_calories = 0

    for nutrient, amount in macros.items():
        total_calories += amount * CALORIES_PER_GRAM[nutrient]

    return total_calories

def user_info():
    age = get_valid_number("How old are you? ", int, 18, 150) 
    sex = get_valid_sex()
    height_in = get_valid_number("What is your height (in inches)? ", float, 0, 100)
    weight_lb = get_valid_number("How much do you weigh (in pounds)? ", float, 0, 1000)
    activity_level = get_valid_choice("activity", ACTIVITY_LEVELS)
    goal = get_valid_choice("goal", GOAL_CHOICES)
    
    height_cm = height_in * 2.54
    weight_kg = weight_lb * 0.45359237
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