from dataclasses import FrozenInstanceError

import pytest

from bitewisely.food import Food, MealItem
from bitewisely.nutrients import Nutrients


@pytest.fixture
def valid_chicken_data() -> dict:
    return {
        "name": "chicken breast",
        "serving_g": 100.0,
        "per_gram": Nutrients(
            kcal=1.65,
            protein_g=0.23,
            carbs_g=0.0,
            fat_g=0.036,
            fiber_g=0.0,
            sugar_g=0.0,
            sodium_mg=0.74,
        ),
    }


def test_chicken_food_values(valid_chicken_data: dict) -> None:
    chicken = Food(**valid_chicken_data)
    assert chicken.name == "chicken breast"
    assert chicken.serving_g == pytest.approx(100.0)
    assert chicken.per_gram.kcal == pytest.approx(1.65)
    assert chicken.per_gram.protein_g == pytest.approx(0.23)
    assert chicken.per_gram.carbs_g == pytest.approx(0.0)
    assert chicken.per_gram.fat_g == pytest.approx(0.036)
    assert chicken.per_gram.fiber_g == pytest.approx(0.0)
    assert chicken.per_gram.sugar_g == pytest.approx(0.0)
    assert chicken.per_gram.sodium_mg == pytest.approx(0.74)


def test_modify_food_values(valid_chicken_data: dict) -> None:
    chicken = Food(**valid_chicken_data)
    with pytest.raises(FrozenInstanceError):
        chicken.serving_g = 0.25


@pytest.mark.parametrize("bad_name", ["", " "])
def test_empty_food_name(valid_chicken_data: dict, bad_name: str) -> None:
    valid_chicken_data["name"] = bad_name
    with pytest.raises(ValueError, match="Food name cannot be empty"):
        Food(**valid_chicken_data)


@pytest.mark.parametrize("bad_serving", [0.0, -2.0])
def test_non_positive_serving_g(valid_chicken_data: dict, bad_serving: float) -> None:
    valid_chicken_data["serving_g"] = bad_serving
    with pytest.raises(ValueError, match="serving_g must be greater than 0"):
        Food(**valid_chicken_data)


def test_valid_meal_item(valid_chicken_data: Food) -> None:
    chicken = Food(**valid_chicken_data)
    item = MealItem(food=chicken, grams=170.0)
    assert item.food == chicken
    assert item.grams == 170


def test_meal_item_is_frozen(valid_chicken_data: Food) -> None:
    chicken = Food(**valid_chicken_data)
    item = MealItem(food=chicken, grams=170.0)
    with pytest.raises(FrozenInstanceError):
        item.grams = 200.00


@pytest.mark.parametrize("bad_grams", [0.0, -50.0])
def test_meal_reject_non_positive_grams(
    valid_chicken_data: dict, bad_grams: float
) -> None:
    chicken = Food(**valid_chicken_data)
    with pytest.raises(ValueError, match="grams must be greater than 0"):
        MealItem(food=chicken, grams=bad_grams)
