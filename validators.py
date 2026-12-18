import math

from constants import VALID_CHOICE_DATA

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