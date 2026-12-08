from final_price import calculate_final_price


def test_no_discount_code_adds_vat():
    result = calculate_final_price(50.0, None)
    assert result == 60.5


def test_welcome_discount_before_vat():
    result = calculate_final_price(100.0, "WELCOME")
    assert result == 108.9
