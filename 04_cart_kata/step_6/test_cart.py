import pytest

from cart import calculate_total


def test_empty_cart_totals_zero():
    assert calculate_total([]) == 0


def test_one_item_is_price_times_quantity():
    items = [{"price": 30.0, "quantity": 2}]  # 60 -> free shipping
    assert calculate_total(items) == 60.0


def test_several_items_are_added_up():
    items = [
        {"price": 30.0, "quantity": 1},
        {"price": 25.0, "quantity": 2},
    ]
    assert calculate_total(items) == 80.0


def test_f5_code_takes_10_percent_off():
    items = [{"price": 50.0, "quantity": 2}]
    assert calculate_total(items, "F5") == 90.0


def test_unknown_code_gives_no_discount():
    items = [{"price": 50.0, "quantity": 2}]
    assert calculate_total(items, "HELLO") == 100.0


def test_shipping_costs_4_99_below_50():
    items = [{"price": 20.0, "quantity": 2}]
    assert calculate_total(items) == 44.99


def test_free_shipping_from_50():
    items = [{"price": 25.0, "quantity": 2}]
    assert calculate_total(items) == 50.0


def test_shipping_uses_the_price_after_the_discount():
    # 55 EUR with F5 -> 49.50 -> below 50, so it pays shipping.
    # The rule did not say! We asked "the business" and decided this.
    items = [{"price": 55.0, "quantity": 1}]
    assert calculate_total(items, "F5") == 54.49


def test_negative_quantity_raises_value_error():
    items = [{"price": 2.5, "quantity": -1}]
    with pytest.raises(ValueError):
        calculate_total(items)
