from dataclasses import dataclass, fields


@dataclass(frozen=True)
class Food:
    name: str
    serving_g: float
    kcal_per_g: float
    protein_per_g: float
    carbs_per_g: float
    fat_per_g: float
    fiber_per_g: float
    sugar_per_g: float
    sodium_mg_per_g: float

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Food name cannot be empty")

        if self.serving_g <= 0:
            raise ValueError("serving_g must be greater than 0")

        for field in fields(self):
            if field.name.endswith("_per_g") and getattr(self, field.name) < 0:
                raise ValueError(f"{field.name} cannot be negative")
