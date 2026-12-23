**Fix:** in `cart.py:11`, change `>` to `>=`.

```python
if amount >= 1000:
```

**Why:** the failing test is `test_free_shipping_at_1000`. Its cart totals exactly 1000, and the docstring says free shipping starts "1000 and up". With `>`, 1000 doesn't qualify, so shipping stays at 60 and the result is 1060 instead of 1000.

I read the code and didn't run pytest, because the run needed approval. By hand, the other two tests pass: `test_subtotal` gives 250, and `test_discount` gives 360 + 60 = 420.

**Next:** make the one-character edit, then run `python -m pytest -q`.
