from datetime import datetime

from store import is_store_open


def test_open_on_a_tuesday_morning():
    tuesday_morning = datetime(2025, 6, 17, 10, 0)
    assert is_store_open(tuesday_morning) is True


def test_closed_on_sundays():
    sunday = datetime(2025, 6, 15, 12, 0)
    assert is_store_open(sunday) is False


def test_closed_after_9pm():
    tuesday_night = datetime(2025, 6, 17, 21, 30)
    assert is_store_open(tuesday_night) is False
