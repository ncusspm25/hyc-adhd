from cart import subtotal, total


def test_subtotal():
    assert subtotal([(100, 2), (50, 1)]) == 250


def test_free_shipping_at_1000():
    assert total([(500, 2)]) == 1000


def test_discount():
    assert total([(400, 1)], discount=0.1) == 420
