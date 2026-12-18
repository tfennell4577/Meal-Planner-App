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

INCHES_TO_CENTIMETERS = 2.54
POUNDS_TO_KILOGRAMS = 0.45359237