# ❌ Typical tests from "write tests for this code" (the AI read the code).
from unittest.mock import patch

import cart
from cart import calculate_total


@patch("cart._line_total", return_value=5)
def test_calls_line_total_for_each_item(line_total):
    calculate_total([{"price": 1, "quantity": 1}, {"price": 1, "quantity": 1}])
    assert line_total.call_count == 2  # tests HOW, not WHAT


def test_line_total():
    assert cart._line_total({"price": 2.5, "quantity": 4}) == 10  # private helper


def test_total_one_item():
    assert calculate_total([{"price": 10, "quantity": 1}]) == 10


def test_total_one_item_again():
    assert calculate_total([{"price": 5, "quantity": 2}]) == 10  # same rule again


def test_total_one_item_once_more():
    assert calculate_total([{"price": 2, "quantity": 5}]) == 10  # and again
