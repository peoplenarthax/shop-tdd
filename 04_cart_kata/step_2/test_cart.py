from cart import calculate_total


def test_empty_cart_totals_zero():
    assert calculate_total([]) == 0


def test_one_item_is_price_times_quantity():
    items = [{"price": 2.5, "quantity": 4}]
    assert calculate_total(items) == 10.0
