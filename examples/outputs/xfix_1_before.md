`test_free_shipping_at_1000` is the failing test. The bug is in `cart.py`, not in the test.

**Cause:** `total()` checks `if amount > 1000:` at `cart.py:11`. The test order is `[(500, 2)]`, so the subtotal is exactly 1000. That doesn't pass a strict `>`, so shipping stays at 60 and `total` returns 1060 instead of 1000. The docstring says "Free shipping for orders of 1000 and up", which means the threshold is inclusive.

**Fix:** change line 11 to:

```python
if amount >= 1000:
```

The other two tests still pass with this change. `test_subtotal` is unaffected. In `test_discount`, 400 × 0.9 + 60 = 420.

I didn't change any files, and I didn't run the tests. I traced the failure by reading the code.

**Unrelated issue:** `coupon_label` isn't covered by a test. It would print `10.0% off` for `0.1`, and floating-point noise can make it uglier for other values, such as `0.07`. You may want to format it explicitly.
