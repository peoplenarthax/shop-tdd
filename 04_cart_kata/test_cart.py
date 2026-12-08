from cart import calculate_total


def test_empty_cart_totals_zero():
    assert calculate_total([]) == 0


# items = [{"price": 2.5, "quantity": 4}]
# Next rule: price x quantity. Write a RED test first!
