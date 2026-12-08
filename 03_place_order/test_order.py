import pytest

from fakes import FakeEmailSender
from order import place_order


def test_order_sends_confirmation():
    # Arrange
    cart = [{"price": 20.0, "quantity": 2}]
    emails = FakeEmailSender()
    # Act
    place_order(cart, "ana@mail.com", emails)
    # Assert
    assert emails.sent == [
        ("ana@mail.com", "Order confirmed")
    ]


def test_empty_cart_sends_no_email():
    emails = FakeEmailSender()
    with pytest.raises(ValueError):
        place_order([], "ana@mail.com", emails)
    assert emails.sent == []
