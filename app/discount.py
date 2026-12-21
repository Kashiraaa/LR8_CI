def final_price(amount: int) -> int:
    """Return order price with a 5% discount from 5000 RUB."""
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")
    if amount >= 5000:
        return amount * 95 // 100
    return amount
