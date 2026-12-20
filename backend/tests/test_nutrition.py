import pytest

from bitewisely.nutrition import amount_per_gram


def test_chicken_protein_per_gram():
    result = amount_per_gram(100, 23)
    assert result == pytest.approx(0.23)


def test_zero_cal_food_returns_zero():
    result = amount_per_gram(240, 0)
    assert result == pytest.approx(0)


def test_zero_serving_raises_error():
    with pytest.raises(ValueError, match="serving size must be greater than 0"):
        amount_per_gram(0, 240)
