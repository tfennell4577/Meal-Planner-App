import math

class User:
    def __init__(self, age, sex, height, weight):
        self.age = age
        self.sex = sex
        self.height = height
        self.weight = weight

    def calculate_bmr(self):
        bmr = (10 * self.weight) + (6.25 * self.height) - (5 * self.age)

        if self.sex == "M":
            return bmr + 5
        elif self.sex == "F":
            return bmr - 161
        else:
            raise ValueError("Sex must be 'M' or 'F'.")

        return bmr

def get_valid_number(prompt, data_type):
    while True:
        try:
            value = data_type(input(prompt))
            if not math.isfinite(value) or value <= 0:
                print("Please enter a valid number.")
                continue
            return value
        
        except ValueError:
            print("Please enter a valid number.")

def get_valid_sex():
    while True:
        sex = input("What sex are you? (Enter 'M' or 'F') ").strip().upper()

        if sex in ('M', 'F'):
            return sex

        print("Invalid input. Please enter 'M' or 'F'.")

def user_info():
    age = get_valid_number("How old are you? ", int) 
    sex = get_valid_sex()
    height = get_valid_number("What is your height (in inches)? ", float)
    weight = get_valid_number("How much do you weigh (in pounds)? ", float)
    
    metric_height = height * 2.54
    metric_weight = weight * 0.45359237
    return age, sex, metric_height, metric_weight

if __name__ == "__main__":
    test_person = User(*user_info())
    test_bmr = test_person.calculate_bmr()
    print(f"Your Basal Metabolic Rate (BMR) is {test_bmr:.2f} calories a day.")