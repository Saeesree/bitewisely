from dataclasses import dataclass

from bitewisely.nutrients import Nutrients


@dataclass(frozen=True)
class Food:
    name: str
    serving_g: float
    per_gram: Nutrients

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Food name cannot be empty")

        if self.serving_g <= 0:
            raise ValueError("serving_g must be greater than 0")


@dataclass(frozen=True)
class MealItem:
    food: Food
    grams: float

    def __post_init__(self) -> None:
        if self.grams <= 0:
            raise ValueError("grams must be greater than 0")
