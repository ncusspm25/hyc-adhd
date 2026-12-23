The failing test is `test_free_shipping_at_1000` in `test_cart.py`.

**Cause:** The docstring in `cart.py` says free shipping applies to orders "of 1000 and up", but line 11 uses a strict comparison:

```python
if amount > 1000:
    shipping = 0
```

The test's cart is `[(500, 2)]`, so the subtotal is exactly 1000. `1000 > 1000` is false, so shipping stays at 60 and `total` returns 1060 instead of 1000.

**Fix:** Change `cart.py:11` to `>=`:

```python
if amount >= 1000:
    shipping = 0
```

The other two tests already pass. `test_discount` gives 400 × 0.9 + 60 = 420, and the change doesn't affect it.

I haven't changed any files and haven't run the tests. This comes from reading the code.
