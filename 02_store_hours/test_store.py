from datetime import datetime

from store import is_store_open


def test_open_on_a_thursday_morning():
    thursday_morning = datetime(2025, 6, 19, 10, 0)
    assert is_store_open(thursday_morning) is True


def test_closed_on_sundays():
    sunday = datetime(2025, 6, 15, 12, 0)
    assert is_store_open(sunday) is False


def test_closed_after_9pm():
    thursday_night = datetime(2025, 6, 19, 21, 30)
    assert is_store_open(thursday_night) is False
