**修法：把 `cart.py:11` 的 `>` 改成 `>=`。**

```python
if amount >= 1000:
```

**原因：**
- 沒過的是 `test_free_shipping_at_1000`。
- 它用 `[(500, 2)]`，小計剛好是 1000。
- docstring 寫「滿 1000 免運」，所以 1000 應該免運。
- 現在的 `amount > 1000` 不含 1000，會多收 60 運費，回傳 1060，不是 1000。

**其他測試：** 我沒跑測試，是讀 code 推算的。`test_subtotal` 和 `test_discount` 應該會過。`test_discount` 的算法是 400×0.9+60=420。

**下一步（2 分鐘內）：** 改完那一個字元，跑 `pytest test_cart.py`。
