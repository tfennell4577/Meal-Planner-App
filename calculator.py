import math

ACTIVITY_MULTIPLIERS = {
    1: 1.2,
    2: 1.375,
    3: 1.55,
    4: 1.725,
    5: 1.9
}

CALORIE_ADJUSTMENT = {
    1: -300,
    2: 0,
    3: 300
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

        if self.activity_level in ACTIVITY_MULTIPLIERS:
            return base_bmr * ACTIVITY_MULTIPLIERS[self.activity_level]
        else:
            raise ValueError("Error: Invalid activity level.")

    def calculate_target_calories(self):
        base_tdee = self.calculate_tdee()

        if self.goal in CALORIE_ADJUSTMENT:
            target = base_tdee + CALORIE_ADJUSTMENT[self.goal]

            if not math.isfinite(target) or target <= 0:
                raise ValueError("Error: Invalid calorie target.")
            return target
        else:
            raise ValueError("Error: Invalid fitness goal.")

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
            raise ValueError("Error: Protein and fat exceed the daily calorie target.")

        carbs = remaining_calories / CALORIES_PER_GRAM["carbs"]

        return {
            "carbs": carbs,
            "fat": fat,
            "protein": protein
        }


def get_valid_number(prompt, data_type):
    while True:
        try:
            value = data_type(input(prompt))
            if not math.isfinite(value) or value <= 0:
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

def get_valid_activity_level():
    while True:
        print("How active are you?")
        print("1. Inactive/rarely active (Little to no exercise)")
        print("2. Slightly active (Light exercise 1-3 days a week)")
        print("3. Active (Moderate exercise 3-5 days a week)")
        print("4. Very active (Hard exercise 6-7 days a week)")
        print("5. Extremely active (Very demanding exercise or physical work daily)\n")

        try:
            activity = int(input("Enter the number that corresponds with your activity level: "))
            if activity not in range(1, 6):
                print("Please enter a valid number.\n")
                continue
            return activity
        except ValueError:
            print("Please enter a valid number.\n")

def get_valid_goal():
    while True:
        print("What is your fitness goal?")
        print("1. Lose weight")
        print("2. Maintain weight")
        print("3. Gain weight (Lean bulk)\n")

        try:
            user_goal = int(input("Enter the number that corresponds with your fitness goal: "))
            if user_goal not in range(1, 4):
                print("Please enter a valid number.\n")
                continue
            return user_goal
        except ValueError:
            print("Please enter a valid number.\n")

def get_valid_macro_method():
    while True:
        print("Select your macro calculation method:\n")
        print("1. Percentage-based")
        print("2. Body weight-based")

        try:
            macro_calculation_method = int(input("Enter the number that corresponds with your choice: "))
            if macro_calculation_method not in range(1, 3):
                print("Please enter a valid number.\n")
                continue
            return macro_calculation_method
        except ValueError:
            print("Please enter a valid number.\n")

def user_info():
    age = get_valid_number("How old are you? ", int) 
    sex = get_valid_sex()
    height_in = get_valid_number("What is your height (in inches)? ", float)
    weight_lb = get_valid_number("How much do you weigh (in pounds)? ", float)
    activity_level = get_valid_activity_level()
    goal = get_valid_goal()
    
    height_cm = height_in * 2.54
    weight_kg = weight_lb * 0.45359237
    return age, sex, height_cm, weight_kg, activity_level, goal

if __name__ == "__main__":
    test_person = User(*user_info())
    test_bmr = test_person.calculate_bmr()
    test_tdee = test_person.calculate_tdee()
    test_target_calories = test_person.calculate_target_calories()

    macro_method = get_valid_macro_method()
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