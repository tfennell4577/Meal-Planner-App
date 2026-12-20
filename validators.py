"""Interactive console helpers that prompt until the user gives valid input."""

import math

from constants import VALID_CHOICE_DATA


def get_valid_number(
        prompt: str,
        data_type: type[int] | type[float],
        min_value: int | float = -math.inf,
        max_value: int | float = math.inf
    ) -> int | float:
    """Prompt repeatedly until the user enters a number within a range.

    Non-numeric, non-finite (inf, nan), and out-of-range input is rejected
    and the user is asked again.

    Args:
        prompt: Text shown to the user.
        data_type: Type used to parse the input (int or float).
        min_value: Smallest accepted value (inclusive). Defaults to
            negative infinity.
        max_value: Largest accepted value (inclusive). Defaults to infinity.

    Returns:
        The validated value, converted to data_type.
    """
    while True:
        try:
            value = data_type(input(prompt))

            if not math.isfinite(value) or not min_value <= value <= max_value:
                print(f"Please enter a number between {min_value} and {max_value}.")
                continue
            return value
        
        except ValueError:
            print(f"Please enter a number between {min_value} and {max_value}.")


def get_valid_sex() -> str:
    """Prompt repeatedly until the user enters 'M' or 'F'.

    Input is case-insensitive and surrounding whitespace is ignored.

    Returns:
        'M' or 'F' (uppercase).
    """
    while True:
        sex = input("What sex are you? (Enter 'M' or 'F') ").strip().upper()

        if sex in ('M', 'F'):
            return sex

        print("Invalid input. Please enter 'M' or 'F'.\n")


def get_valid_choice(
        category: str, choices: dict[int, str | dict[str, str | int | float]]
    ) -> int:
    """Display a numbered menu and prompt until the user picks a valid option.

    The question and input prompt text come from VALID_CHOICE_DATA[category].
    Each value in choices may be a plain string or a dict with a 'label' key.

    Args:
        category: Key into VALID_CHOICE_DATA selecting the menu text.
        choices: Dict mapping option number (int) to a label string or a
            dict containing a 'label' entry.

    Returns:
        The selected option number, which is guaranteed to be a key in choices.

    Raises:
        KeyError: If category is not in VALID_CHOICE_DATA.
    """
    question = VALID_CHOICE_DATA[category]["question"]
    prompt = VALID_CHOICE_DATA[category]["prompt"]

    while True:
        print(question)
        for number, choice in choices.items():
            if isinstance(choice, dict):
                print(f"{number}. {choice['label']}")
            else:
                print(f"{number}. {choice}")
    
        try:
            user_choice = int(input(prompt))

            if user_choice not in choices:
                print("Please enter a valid number.\n")
                continue       
            return user_choice
        except ValueError:
            print("Please enter a valid number.\n")