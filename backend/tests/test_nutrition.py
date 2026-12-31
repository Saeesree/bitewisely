import pytest

from bitewisely.food import Food, MealItem
from bitewisely.nutrients import Nutrients
from bitewisely.nutrition import (
    amount_per_gram,
    food_from_label,
    meal_nutrients,
    nutrients_for_portion,
)


@pytest.fixture
def chicken_food() -> Food:
    return Food(
        name="chicken breast",
        serving_g=100.0,
        per_gram=Nutrients(
            kcal=1.65,
            protein_g=0.23,
            carbs_g=0.0,
            fat_g=0.036,
            fiber_g=0.0,
            sugar_g=0.0,
            sodium_mg=0.74,
        ),
    )


def test_chicken_protein_per_gram():
    result = amount_per_gram(100, 23)
    assert result == pytest.approx(0.23)


def test_zero_cal_food_returns_zero():
    result = amount_per_gram(240, 0)
    assert result == pytest.approx(0)


def test_zero_serving_raises_error():
    with pytest.raises(ValueError, match="serving size must be greater than 0"):
        amount_per_gram(0, 240)


def test_nutrients_for_portion(chicken_food: Food):
    chicken = nutrients_for_portion(chicken_food, 200)
    assert chicken.kcal == pytest.approx(330.0)
    assert chicken.protein_g == pytest.approx(46.0)
    assert chicken.carbs_g == pytest.approx(0.0)
    assert chicken.fat_g == pytest.approx(7.2)
    assert chicken.fiber_g == pytest.approx(0.0)
    assert chicken.sugar_g == pytest.approx(0.0)
    assert chicken.sodium_mg == pytest.approx(148)


def test_nutrients_for_zero_portion(chicken_food: Food):
    chicken = nutrients_for_portion(chicken_food, 0)
    assert chicken.kcal == pytest.approx(0.0)
    assert chicken.protein_g == pytest.approx(0.0)
    assert chicken.carbs_g == pytest.approx(0.0)
    assert chicken.fat_g == pytest.approx(0.0)
    assert chicken.fiber_g == pytest.approx(0.0)
    assert chicken.sugar_g == pytest.approx(0.0)
    assert chicken.sodium_mg == pytest.approx(0.0)


def test_nutrients_for_negative_portion(chicken_food: Food):
    with pytest.raises(ValueError, match="portion size cannot be negative"):
        nutrients_for_portion(chicken_food, -200)


def test_meal_nutrients_sums_multiple_items() -> None:
    chicken = Food(
        name="chicken breast",
        serving_g=100.0,
        per_gram=Nutrients(1.65, 0.23, 0.0, 0.036, 0.0, 0.0, 0.74),
    )
    rice = Food(
        name="white rice",
        serving_g=100.0,
        per_gram=Nutrients(1.30, 0.027, 0.28, 0.003, 0.004, 0.001, 0.01),
    )
    items = [
        MealItem(food=chicken, grams=100.0),  # 165 kcal, 23g protein
        MealItem(food=rice, grams=200.0),  # 260 kcal, 5.4g protein
    ]

    total = meal_nutrients(items)

    assert total.kcal == pytest.approx(425.0)
    assert total.protein_g == pytest.approx(28.4)
    assert total.carbs_g == pytest.approx(56.0)


def test_meal_nutrients_empty_list() -> None:
    total = meal_nutrients([])
    assert total == Nutrients(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)


def test_food_from_label():
    per_serving = Nutrients(165.0, 23.0, 0.0, 3.6, 0.0, 0.0, 74.0)
    chicken = food_from_label("chicken breast", 100.0, per_serving)
    assert chicken.name == "chicken breast"
    assert chicken.serving_g == pytest.approx(100.0)
    assert chicken.per_gram.kcal == pytest.approx(1.65)
    assert chicken.per_gram.fat_g == pytest.approx(0.036)
    assert chicken.per_gram.protein_g == pytest.approx(0.23)


@pytest.mark.parametrize("bad_serving", [0.0, -1.0])
def test_serving_size_food_from_label(bad_serving: float):
    per_serving = Nutrients(165.0, 23.0, 0.0, 3.6, 0.0, 0.0, 74.0)
    with pytest.raises(ValueError, match="serving size must be greater than 0"):
        food_from_label("chicken breast", bad_serving, per_serving)


@pytest.mark.parametrize("bad_name", ["", " "])
def test_empty_name_food_from_label(bad_name):
    per_serving = Nutrients(165.0, 23.0, 0.0, 3.6, 0.0, 0.0, 74.0)
    with pytest.raises(ValueError, match="Food name cannot be empty"):
        food_from_label(bad_name, 100.0, per_serving)
