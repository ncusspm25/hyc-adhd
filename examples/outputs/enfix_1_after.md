**Fix:** in `cart.py:11`, change `amount > 1000` to `amount >= 1000`.

**Why it fails:** `test_free_shipping_at_1000` uses a subtotal of exactly 1000 (500 × 2). The `>` check is false at 1000, so shipping stays at 60 and `total` returns 1060 instead of 1000. The docstring says "滿 1000 免運" (free shipping at 1000 or more), so the code is wrong and the test is right.

The other two tests already pass. `test_discount` gives 400 × 0.9 + 60 = 420.

**Next:** make the one-character edit, then run `pytest test_cart.py`. I haven't changed any files.
