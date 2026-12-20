def amount_per_gram(serving_g: float, amount: float) -> float:
    if serving_g <= 0:
        raise ValueError("serving size must be greater than 0")
    return amount / serving_g
