"""Unit tests for user profiles and nutritional calculations."""

import pytest

from calculator import User

from utils import calculate_macro_calories


@pytest.fixture
def sample_user() -> User:
    """Create a sample user for nutritional calculation tests.

    Returns:
        A valid User instance with moderate activity and a weight maintenance goal.
    """
    return User(age=20, sex="M", height_cm=177.8, weight_kg=72.5747792, activity_level=3, goal=2)


@pytest.mark.parametrize(
    "age, sex, height_cm, weight_kg, expected",
    [
        (20, "M", 177.8, 72.5747792, 1741.997792),
        (20, "F", 177.8, 72.5747792, 1575.997792),
        (25, "M", 180, 80, 1805),
        (25, "F", 180, 80, 1639),
        (30, "M", 170, 70, 1617.5),
        (30, "F", 170, 70, 1451.5)
    ]
)
def test_calculate_bmr(
    age: int,
    sex: str,
    height_cm: float,
    weight_kg: float,
    expected: float
) -> None:
    """Verify BMR estimates for different user profiles.

    Args:
        age: Age in years.
        sex: Supported BMR equation option.
        height_cm: Height in centimeters.
        weight_kg: Weight in kilograms.
        expected: Expected BMR in kcal/day.
    """
    test_person = User(age, sex, height_cm, weight_kg, activity_level=3, goal=2)

    assert test_person.calculate_bmr() == pytest.approx(expected)


@pytest.mark.parametrize(
    "activity_level, expected", 
    [
        (1, 2090.3973504),
        (2, 2395.247),
        (3, 2700.0965776),
        (4, 3004.9461912),
        (5, 3309.7958048)
    ]
)
def test_calculate_tdee(sample_user: User, activity_level: int, expected: float) -> None:
    """Verify TDEE estimates across different activity levels.

    Args:
        sample_user: Valid user profile provided by a fixture.
        activity_level: Selected activity level.
        expected: Expected TDEE in kcal/day.
    """
    sample_user.activity_level = activity_level

    assert sample_user.calculate_tdee() == pytest.approx(expected)


@pytest.mark.parametrize(
    "goal, expected",
    [
        (1, 2400.0965776),
        (2, 2700.0965776),
        (3, 3000.0965776)
    ]
)
def test_calculate_target_calories(sample_user: User, goal: int, expected: float) -> None:
    """Verify daily calorie targets across different fitness goals.

    Args:
        sample_user: Valid user profile provided by a fixture.
        goal: Selected fitness goal.
        expected: Expected daily calorie target in kcal.
    """
    sample_user.goal = goal
    
    assert sample_user.calculate_target_calories() == pytest.approx(expected)


def test_calculate_percentage_macros(sample_user: User) -> None:
    """Verify macronutrient targets using fixed calorie percentages.

    Args:
        sample_user: Valid user profile provided by a fixture.
    """
    expected = {
        "carbs": 303.76086498,
        "fat": 75.00268271,
        "protein": 202.50724332
    }

    assert sample_user.calculate_percentage_macros() == pytest.approx(expected)


def test_calculate_weight_based_macros(sample_user: User) -> None:
    """Verify body weight-based macronutrient targets.

    Args:
        sample_user: Valid user profile provided by a fixture.
    """
    expected = {
        "carbs": 390.14846158,
        "fat": 75.00268271,
        "protein": 116.11964672
    }

    assert sample_user.calculate_weight_based_macros() == pytest.approx(expected)


def test_percentage_macro_calorie_consistency(sample_user: User) -> None:
    """Verify percentage-based macros match the calorie target.

    Args:
        sample_user: Valid user profile provided by a fixture.
    """
    macros = sample_user.calculate_percentage_macros()
    target_calories = sample_user.calculate_target_calories()

    assert calculate_macro_calories(macros) == pytest.approx(target_calories)


def test_weight_based_macro_calorie_consistency(sample_user: User) -> None:
    """Verify weight-based macros match the calorie target.

    Args:
        sample_user: Valid user profile provided by a fixture.
    """
    macros = sample_user.calculate_weight_based_macros()
    target_calories = sample_user.calculate_target_calories()

    assert calculate_macro_calories(macros) == pytest.approx(target_calories)


@pytest.mark.parametrize(
    "age",
    [
        17,
        151,
        -1,
        0,
        20.5,
        20.0,
        "20",
        None,
        True
    ]
)
def test_invalid_age(age: int | float | str | None | bool) -> None:
    """Verify that unsupported age values are rejected.

    Args:
        age: Invalid age supplied to the User constructor.
    """
    with pytest.raises(ValueError):
        User(age, "M", 177.8, 72.57, 3, 2)


@pytest.mark.parametrize(
    "sex", ["X", "", "male", "m", None]
)
def test_invalid_sex(sex: str | None) -> None:
    """Verify that unsupported sex values are rejected.

    Args:
        sex: Invalid sex supplied to the User constructor.
    """
    with pytest.raises(ValueError):
        User(20, sex, 177.8, 72.57, 3, 2)


@pytest.mark.parametrize(
    "height_cm",
    [
        0,
        -10,
        float("nan"),
        float("inf"),
        "177.8",
        None,
        True
    ]
)
def test_invalid_height(height_cm: int | float | str | None | bool) -> None:
    """Verify that unsupported height values are rejected.

    Args:
        height_cm: Invalid height supplied to the User constructor.
    """
    with pytest.raises(ValueError):
        User(20, "M", height_cm, 72.57, 3, 2)


@pytest.mark.parametrize(
    "weight_kg",
    [
        0,
        -70,
        float("nan"),
        float("inf"),
        "72.57",
        None,
        True
    ]
)
def test_invalid_weight(weight_kg: int | float | str | None | bool) -> None:
    """Verify that unsupported weight values are rejected.

    Args:
        weight_kg: Invalid weight supplied to the User constructor.
    """
    with pytest.raises(ValueError):
        User(20, "M", 177.8, weight_kg, 3, 2)


@pytest.mark.parametrize(
    "activity_level", [0, 6, -1, 1.0, "3", None, True]
)
def test_invalid_activity_level(activity_level: int | float | str | None | bool) -> None:
    """Verify that unsupported activity level values are rejected.

    Args:
        activity_level: Invalid activity level supplied to the User constructor.
    """
    with pytest.raises(ValueError):
        User(20, "M", 177.8, 72.57, activity_level, 2)


@pytest.mark.parametrize(
    "goal", [0, 4, -1, 1.0, "2", None, True]
)
def test_invalid_goal(goal: int | float | str | None | bool) -> None:
    """Verify that unsupported goal values are rejected.

    Args:
        goal: Invalid goal supplied to the User constructor.
    """
    with pytest.raises(ValueError):
        User(20, "M", 177.8, 72.57, 3, goal)


def test_invalid_bmr() -> None:
    """Verify that a non-positive calculated BMR is rejected."""
    invalid_user = User(age=150, sex="F", height_cm=100, weight_kg=10, activity_level=1, goal=2)

    with pytest.raises(ValueError, match="Invalid BMR"):
        invalid_user.calculate_bmr()


def test_invalid_target_calories() -> None:
    """Verify that a non-positive calorie target is rejected."""
    invalid_user = User(age=100, sex="F", height_cm=100, weight_kg=20, activity_level=1, goal=1)

    with pytest.raises(ValueError, match="Invalid calorie target"):
        invalid_user.calculate_target_calories()


def test_insufficient_calories_for_macros() -> None:
    """Verify that negative remaining carbohydrate calories are rejected."""
    invalid_user = User(age=90, sex="F", height_cm=120, weight_kg=30, activity_level=1, goal=1)

    with pytest.raises(ValueError, match="Protein and fat exceed the daily calorie target"):
        invalid_user.calculate_weight_based_macros()


@pytest.mark.parametrize(
    "age", [18, 150]
)
def test_valid_age_boundaries(age: int) -> None:
    """Verify that inclusive age boundaries are accepted.

    Args:
        age: Supported minimum or maximum age.
    """
    test_person = User(age, "M", 177.8, 72.57, 3, 2)

    assert test_person.age == age


def test_calculate_bmr_invalid_sex(sample_user: User) -> None:
    """Verify that BMR calculation rejects an invalid sex after construction.

    Args:
        sample_user: Valid user profile provided by a fixture.
    """
    sample_user.sex = "X"

    with pytest.raises(ValueError, match="Invalid sex"):
        sample_user.calculate_bmr()


def test_calculate_tdee_invalid_activity_level(sample_user: User) -> None:
    """Verify that TDEE rejects an invalid activity level after construction.

    Args:
        sample_user: Valid user profile provided by a fixture.
    """
    sample_user.activity_level = 6

    with pytest.raises(ValueError, match="Invalid activity level"):
        sample_user.calculate_tdee()


def test_calculate_target_calories_goal(sample_user: User) -> None:
    """Verify that calorie target calculation rejects an invalid fitness goal.

    Args:
        sample_user: Valid user profile provided by a fixture.
    """
    sample_user.goal = 6

    with pytest.raises(ValueError, match="Invalid fitness goal"):
        sample_user.calculate_target_calories()