def calculate_total(price: int, quantity: int) -> int:
    if price < 0:
        raise ValueError("Price cannot be negative")
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    return price * quantity
