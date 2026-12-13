class User:
    def __init__(self, age, sex, height, weight):
        self.age = age
        self.sex = sex
        self.height = height
        self.weight = weight

    def calculate_bmr(self):
        if self.sex == "M":
            BMR = (10 * self.weight) + (6.25 * self.height) - (5 * self.age) + 5
        elif self.sex == "F":
            BMR = (10 * self.weight) + (6.25 * self.height) - (5 * self.age) - 161

        return BMR


def user_info():
    age = int(input("How old are you? "))
    sex = input("What sex are you? (Enter 'M' or 'F') ").upper()
    height = float(input("What is your height (in inches)? "))
    weight = float(input("How much do you weigh (in pounds)? "))
    
    metric_height = height * 2.54
    metric_weight = weight * 0.45359237
    return age, sex, metric_height, metric_weight

test_person = User(*user_info())
test_bmr = test_person.calculate_bmr()
print(f"Your Basal Metabolic Rate (BMR) is {test_bmr.2f} calories a day.")