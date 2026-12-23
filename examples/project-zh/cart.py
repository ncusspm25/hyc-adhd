"""購物車金額計算。"""


def subtotal(items):
    return sum(price * qty for price, qty in items)


def total(items, discount=0.0, shipping=60):
    """discount 是折扣比例，0.1 代表打九折；滿 1000 免運。"""
    amount = subtotal(items)
    if amount > 1000:
        shipping = 0
    return round(amount * (1 - discount) + shipping)


def coupon_label(discount):
    return f"{discount * 100}% off"
