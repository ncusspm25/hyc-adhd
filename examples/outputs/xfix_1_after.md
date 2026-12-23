**Fix:** in `cart.py` line 11, change `>` to `>=`.

```python
if amount >= 1000:
```

**Why:** the failing test is `test_free_shipping_at_1000`. The cart is exactly 1000, and `amount > 1000` is false for 1000. Shipping stays at 60, so `total` returns 1060 instead of 1000. The docstring says "1000 and up", so the code is wrong and the test is right.

The other two tests (`test_subtotal`, `test_discount`) already pass.

**Next:** make the one-character edit, then run `pytest test_cart.py`.
