from cart import calculate_total


def test_empty_cart_totals_zero():
    assert calculate_total([]) == 0
