from dataclasses import FrozenInstanceError

import pytest

from bitewisely.food import Food


@pytest.fixture
def valid_chicken_data() -> dict:
    return {
        "name": "chicken breast",
        "serving_g": 100.0,
        "kcal_per_g": 1.65,
        "protein_per_g": 0.23,
        "carbs_per_g": 0.0,
        "fat_per_g": 0.036,
        "fiber_per_g": 0.0,
        "sugar_per_g": 0.0,
        "sodium_mg_per_g": 0.74,
    }


def test_chicken_food_values(valid_chicken_data: dict) -> None:
    chicken = Food(**valid_chicken_data)
    assert chicken.name == "chicken breast"
    assert chicken.serving_g == pytest.approx(100.0)
    assert chicken.kcal_per_g == pytest.approx(1.65)
    assert chicken.protein_per_g == pytest.approx(0.23)
    assert chicken.carbs_per_g == pytest.approx(0.0)
    assert chicken.fat_per_g == pytest.approx(0.036)
    assert chicken.fiber_per_g == pytest.approx(0.0)
    assert chicken.sugar_per_g == pytest.approx(0.0)
    assert chicken.sodium_mg_per_g == pytest.approx(0.74)


def test_modify_food_values(valid_chicken_data: dict) -> None:
    chicken = Food(**valid_chicken_data)
    with pytest.raises(FrozenInstanceError):
        chicken.protein_per_g = 0.25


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


@pytest.mark.parametrize(
    "nutrient_field",
    [
        "kcal_per_g",
        "protein_per_g",
        "carbs_per_g",
        "fat_per_g",
        "fiber_per_g",
        "sugar_per_g",
        "sodium_mg_per_g",
    ],
)
def test_negative_nutrition(valid_chicken_data: dict, nutrient_field: str) -> None:
    valid_chicken_data[nutrient_field] = -0.1
    with pytest.raises(ValueError, match=f"{nutrient_field} cannot be negative"):
        Food(**valid_chicken_data)
