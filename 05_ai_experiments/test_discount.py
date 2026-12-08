from discount import apply_discount


def test_discount_code_takes_10_percent_off():
    # Arrange
    price = 100.0
    # Act
    result = apply_discount(price, "F5")
    # Assert
    assert result == 90.0


def test_lowercase_code_gets_discount():
    assert apply_discount(100, "f5") == 90
