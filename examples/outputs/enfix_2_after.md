**Fix:** in `cart.py:11`, change `>` to `>=`.

```python
if amount >= 1000:
```

**Why:** `test_free_shipping_at_1000` fails. The cart total is exactly 1000, and the docstring says "滿 1000 免運" (free shipping at 1000 or more). `amount > 1000` is false at 1000, so shipping stays at 60 and `total` returns 1060 instead of 1000.

The other two tests already pass: `test_subtotal` and `test_discount` (360 + 60 = 420). I didn't run them, only traced them by hand.

**Next:** make that one-character edit, then run `pytest test_cart.py`.
