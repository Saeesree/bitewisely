import pytest

from bitewisely.nutrition import amount_per_gram, nutrition_for_portion


def test_chicken_protein_per_gram():
    result = amount_per_gram(100, 23)
    assert result == pytest.approx(0.23)


def test_zero_cal_food_returns_zero():
    result = amount_per_gram(240, 0)
    assert result == pytest.approx(0)


def test_zero_serving_raises_error():
    with pytest.raises(ValueError, match="serving size must be greater than 0"):
        amount_per_gram(0, 240)


def test_protein_for_portion():
    result = nutrition_for_portion(0.23, 150)
    assert result == pytest.approx(34.5)


def test_zero_nutrition_for_portion():
    result = nutrition_for_portion(0, 100)
    assert result == pytest.approx(0)


def test_nutrition_for_zero_portion():
    result = nutrition_for_portion(0.23, 0)
    assert result == pytest.approx(0)


def test_nutrition_for_negative_portion():
    with pytest.raises(ValueError, match="portion size cannot be negative"):
        nutrition_for_portion(0.23, -100)
