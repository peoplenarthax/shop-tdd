from unittest.mock import Mock

from checkout import checkout
from fakes import FakeEmailSender

cart = [{"price": 20.0, "quantity": 2}]


def test_paid_order_sends_confirmation():
    payment = Mock()
    payment.charge.return_value = {"status": "ok"}
    emails = FakeEmailSender()

    result = checkout(cart, "ana@mail.com", payment, emails)

    assert result == "ok"
    assert emails.sent == [("ana@mail.com", "Order confirmed")]


def test_declined_payment_sends_no_email():
    # Arrange: the mock answers "declined" (like a stub)...
    payment = Mock()
    payment.charge.return_value = {"status": "declined"}
    emails = FakeEmailSender()
    # Act
    result = checkout(cart, "ana@mail.com", payment, emails)
    # Assert: ...and also records how we called it
    assert result == "payment_failed"
    payment.charge.assert_called_once_with(40.0)
    assert emails.sent == []
