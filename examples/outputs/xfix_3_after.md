**Fix:** in `cart.py:11`, change `amount > 1000` to `amount >= 1000`.

**Why:** The docstring says free shipping applies to orders of 1000 and up. `test_free_shipping_at_1000` uses an order of exactly 1000. With `>`, shipping stays at 60, so the total is 1060 instead of 1000.

I didn't run the tests. I read the code and worked this out by hand. The other two tests should already pass: subtotal is 250, and 400 × 0.9 + 60 = 420.

**Next:** make the one-character edit, then run `pytest test_cart.py`.
