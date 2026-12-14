import math

activity_multipliers = {
            1: 1.2,
            2: 1.375,
            3: 1.55,
            4: 1.725,
            5: 1.9
        }

class User:
    def __init__(self, age, sex, height, weight, activity_level):
        self.age = age
        self.sex = sex
        self.height = height
        self.weight = weight
        self.activity_level = activity_level

    def calculate_bmr(self):
        bmr = (10 * self.weight) + (6.25 * self.height) - (5 * self.age)

        if self.sex == "M":
            return bmr + 5
        elif self.sex == "F":
            return bmr - 161
        else:
            raise ValueError("Sex must be 'M' or 'F'.\n")

    def calculate_tdee(self):
        base_bmr = self.calculate_bmr()

        if self.activity_level in activity_multipliers:
            return base_bmr * activity_multipliers[self.activity_level]
        else:
            raise ValueError("Error: Invalid activity level.")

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
            

def user_info():
    age = get_valid_number("How old are you? ", int) 
    sex = get_valid_sex()
    us_height = get_valid_number("What is your height (in inches)? ", float)
    us_weight = get_valid_number("How much do you weigh (in pounds)? ", float)
    activity_level = get_valid_activity_level()
    
    height = us_height * 2.54
    weight = us_weight * 0.45359237
    return age, sex, height, weight, activity_level

if __name__ == "__main__":
    test_person = User(*user_info())
    test_bmr = test_person.calculate_bmr()
    test_tdee = test_person.calculate_tdee()
    print(f"\nYour Basal Metabolic Rate (BMR) is {test_bmr:.2f} calories a day.")
    print(f"Your Total Daily Energy Expenditure (TDEE) is {test_tdee:.2f} calories a day.")