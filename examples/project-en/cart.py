"""Cart totals."""


def subtotal(items):
    return sum(price * qty for price, qty in items)


def total(items, discount=0.0, shipping=60):
    """discount is a fraction: 0.1 means 10% off. Free shipping for orders of 1000 and up."""
    amount = subtotal(items)
    if amount > 1000:
        shipping = 0
    return round(amount * (1 - discount) + shipping)


def coupon_label(discount):
    return f"{discount * 100}% off"
