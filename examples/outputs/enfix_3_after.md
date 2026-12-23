**Fix:** in `cart.py:11`, change `>` to `>=`.

```python
if amount >= 1000:
```

**Why:** `test_free_shipping_at_1000` fails. The cart is `[(500, 2)]`, so the subtotal is exactly 1000. The docstring says "滿 1000 免運", which means 1000 and up gets free shipping. The code uses `amount > 1000`, so 1000 still pays 60 shipping. The result is 1060, and the test expects 1000.

I read the code and traced the three tests by hand. I didn't run pytest. By my trace, the other two tests (`test_subtotal` and `test_discount`) already pass, and the one-character change doesn't affect them.

**Next:** make the edit, then run `python -m pytest test_cart.py`.
