from cart import calculate_total


def test_empty_cart_totals_zero():
    assert calculate_total([]) == 0


def test_one_item_is_price_times_quantity():
    items = [{"price": 2.5, "quantity": 4}]
    assert calculate_total(items) == 10.0


def test_several_items_are_added_up():
    items = [
        {"price": 2.5, "quantity": 4},
        {"price": 1.0, "quantity": 3},
    ]
    assert calculate_total(items) == 13.0


def test_f5_code_takes_10_percent_off():
    items = [{"price": 20.0, "quantity": 2}]
    assert calculate_total(items, "F5") == 36.0


def test_unknown_code_gives_no_discount():
    items = [{"price": 20.0, "quantity": 2}]
    assert calculate_total(items, "HELLO") == 40.0
