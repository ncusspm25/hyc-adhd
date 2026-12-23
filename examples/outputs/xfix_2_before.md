The failing test is `test_free_shipping_at_1000`.

**Cause:** In `cart.py:11`, the free-shipping check is `if amount > 1000:`. The docstring says free shipping applies to orders of 1000 and up. The test uses an order of exactly 1000 (`500 * 2`), so the check is false and 60 shipping is added. The result is 1060 instead of 1000.

**Fix:** Change line 11 to use `>=`:

```python
if amount >= 1000:
    shipping = 0
```

I didn't run the tests. By reading the code, the other two (`test_subtotal` and `test_discount`) should already pass, and `test_discount` works out to 360 + 60 = 420. I haven't changed any files.

One more thing I noticed, which isn't tied to the failing test. The free-shipping check uses the amount before the discount. If you want the threshold to apply after the discount, that would be a separate change.
