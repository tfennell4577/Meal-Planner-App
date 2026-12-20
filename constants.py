"""Constants for the nutrition calculator: menu text, lookup tables, and conversion factors."""

#: Menu text for get_valid_choice, keyed by category. Each entry has a
#: "question" (heading shown above the options) and a "prompt" (input text).
VALID_CHOICE_DATA = {
    "activity": {
        "question": "How active are you?",
        "prompt": "Enter the number that corresponds with your activity level: "
    },
    "goal": {
        "question": "What is your fitness goal?",
        "prompt": "Enter the number that corresponds with your fitness goal: "
    },
    "macro method": {
        "question": "Select your macro calculation method:",
        "prompt": "Enter the number that corresponds with your choice: "
    }
}

#: Activity options keyed by menu number. "multiplier" is the unitless factor
#: applied to BMR to estimate TDEE.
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
        "label": "Extremely active (Very demanding exercise or physical work daily)",
        "multiplier": 1.9
    }
}

#: Goal options keyed by menu number. "adjustment" is the daily calorie change
#: (kcal/day) applied to TDEE to get the target; negative means a deficit.
GOAL_CHOICES = {
    1: {
        "label": "Lose weight",
        "adjustment": -300
    },
    2: {
        "label": "Maintain weight",
        "adjustment": 0
    },
    3: {
        "label": "Gain weight (Lean bulk)",
        "adjustment": 300
    }
}

#: Macro calculation methods keyed by menu number (1 = percentage-based,
#: 2 = body weight-based).
MACRO_METHOD_CHOICES = {
    1: "Percentage-based",
    2: "Body weight-based"
}

#: Share of target calories (fraction, sums to 1.0) given to each macro in
#: the percentage-based method.
MACRO_PERCENTAGES = {
    "carbs": 0.45,
    "fat": 0.25,
    "protein": 0.3
}

#: Energy density of each macronutrient in kcal per gram.
CALORIES_PER_GRAM = {
    "carbs": 4,
    "fat": 9,
    "protein": 4
}

#: Protein target for the body weight-based method, in grams per kg of body weight.
PROTEIN_PER_KG = 1.6

#: Share of target calories (fraction) allotted to fat in the body
#: weight-based method.
FAT_PERCENTAGE = 0.25

#: Multiply inches by this to get centimeters.
INCHES_TO_CENTIMETERS = 2.54

#: Multiply pounds by this to get kilograms.
POUNDS_TO_KILOGRAMS = 0.45359237

#: Minimum supported user age, in years.
MIN_AGE = 18

#: Maximum supported user age, in years.
MAX_AGE = 150

#: Minimum accepted console height, in inches.
MIN_HEIGHT_IN = 1.0

#: Maximum accepted console height, in inches.
MAX_HEIGHT_IN = 100.0

#: Minimum accepted console weight, in pounds.
MIN_WEIGHT_LB = 1.0

#: Maximum accepted console weight, in pounds.
MAX_WEIGHT_LB = 1000.0