# ✅ One test per rule. Only inputs and outputs.
from cart import calculate_total


def test_empty_cart_is_zero():
    assert calculate_total([]) == 0


def test_price_times_quantity():
    assert calculate_total([{"price": 2.5, "quantity": 4}]) == 10


def test_several_products_add_up():
    items = [{"price": 10, "quantity": 1}, {"price": 5, "quantity": 2}]
    assert calculate_total(items) == 20


def test_f5_code_takes_10_percent_off():
    assert calculate_total([{"price": 40, "quantity": 1}], "F5") == 36
