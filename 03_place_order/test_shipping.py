from shipping import CarrierDown, shipping_cost


class StubCarrier:
    """A stub: returns a prepared answer. No real API involved."""

    def __init__(self, price=None, down=False):
        self.price, self.down = price, down

    def quote(self, total):
        if self.down:
            raise CarrierDown()
        return self.price


def test_free_shipping_from_50():
    assert shipping_cost(60, StubCarrier(price=3.5)) == 0


def test_uses_carrier_price():
    assert shipping_cost(30, StubCarrier(price=3.5)) == 3.5


def test_carrier_down_uses_backup_price():
    assert shipping_cost(30, StubCarrier(down=True)) == 4.99
