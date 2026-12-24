from dataclasses import fields
from bitewisely.nutrients import Nutrients
from bitewisely.food import Food

def amount_per_gram(serving_g: float, amount: float) -> float:
    if serving_g <= 0:
        raise ValueError("serving size must be greater than 0")
    return amount / serving_g


def nutrition_for_portion(nutrition_per_gram: float, portion: float) -> float:
    if portion < 0:
        raise ValueError("portion size cannot be negative")
    return nutrition_per_gram * portion

def nutrients_for_portion(food: Food, portion:float) -> Nutrients:
    if portion < 0:
        raise ValueError('portion size cannot be negative')
    portion_values = {
        field.name: getattr(food.per_gram, field.name)*portion for field in fields(Nutrients)
    }
    return Nutrients(**portion_values)