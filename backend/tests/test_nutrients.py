from dataclasses import FrozenInstanceError

import pytest

from bitewisely.nutrients import Nutrients


@pytest.fixture
def valid_chicken_nutrients() -> dict:
    return {
        "kcal": 1.65,
        "protein_g": 0.23,
        "carbs_g": 0.0,
        "fat_g": 0.036,
        "fiber_g": 0.0,
        "sugar_g": 0.0,
        "sodium_mg": 0.74,
    }


def test_chicken_nutrients(valid_chicken_nutrients: dict) -> None:
    chicken = Nutrients(**valid_chicken_nutrients)
    assert chicken.kcal == pytest.approx(1.65)
    assert chicken.protein_g == pytest.approx(0.23)
    assert chicken.carbs_g == pytest.approx(0.0)
    assert chicken.fat_g == pytest.approx(0.036)
    assert chicken.fiber_g == pytest.approx(0.0)
    assert chicken.sugar_g == pytest.approx(0.0)
    assert chicken.sodium_mg == pytest.approx(0.74)


def test_modify_nutrients_values(valid_chicken_nutrients: dict) -> None:
    chicken = Nutrients(**valid_chicken_nutrients)
    with pytest.raises(FrozenInstanceError):
        chicken.protein_g = 0.25


@pytest.mark.parametrize(
    "nutrient_field",
    [
        "kcal",
        "protein_g",
        "carbs_g",
        "fat_g",
        "fiber_g",
        "sugar_g",
        "sodium_mg",
    ],
)
def test_negative_nutrients(valid_chicken_nutrients: dict, nutrient_field: str):
    valid_chicken_nutrients[nutrient_field] = -0.1
    with pytest.raises(ValueError, match=f"{nutrient_field} cannot be negative"):
        Nutrients(**valid_chicken_nutrients)


@pytest.fixture
def olive_oil_nutrients() -> dict:
    return {
        "kcal": 8.84,
        "protein_g": 0,
        "carbs_g": 0,
        "fat_g": 1,
        "fiber_g": 0,
        "sugar_g": 0,
        "sodium_mg": 0.02,
    }


def test_meal_nutrients(
    olive_oil_nutrients: dict, valid_chicken_nutrients: dict
) -> None:
    chicken = Nutrients(**valid_chicken_nutrients)
    olive_oil = Nutrients(**olive_oil_nutrients)

    total = chicken + olive_oil

    assert total.kcal == pytest.approx(10.49)
    assert total.protein_g == pytest.approx(0.23)
    assert total.carbs_g == pytest.approx(0)
    assert total.fat_g == pytest.approx(1.036)
    assert total.fiber_g == pytest.approx(0)
    assert total.sugar_g == pytest.approx(0)
    assert total.sodium_mg == pytest.approx(0.76)
