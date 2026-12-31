from dataclasses import fields

from bitewisely.food import Food, MealItem
from bitewisely.nutrients import Nutrients


def amount_per_gram(serving_g: float, amount: float) -> float:
    if serving_g <= 0:
        raise ValueError("serving size must be greater than 0")
    return amount / serving_g


def nutrients_for_portion(food: Food, portion: float) -> Nutrients:
    if portion < 0:
        raise ValueError("portion size cannot be negative")
    portion_values = {
        field.name: getattr(food.per_gram, field.name) * portion
        for field in fields(Nutrients)
    }
    return Nutrients(**portion_values)


def meal_nutrients(items: list[MealItem]) -> Nutrients:
    total = Nutrients(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
    for item in items:
        total = total + nutrients_for_portion(item.food, item.grams)
    return total


def food_from_label(name: str, serving_g: float, per_serving: Nutrients) -> Food:
    per_gram_values = {}
    for field in fields(Nutrients):
        per_gram_values[field.name] = amount_per_gram(
            serving_g, getattr(per_serving, field.name)
        )

    per_gram = Nutrients(**per_gram_values)

    return Food(name=name, serving_g=serving_g, per_gram=per_gram)
