from password import is_valid_password


def test_short_password_is_invalid():
    assert is_valid_password("abc1") is False


def test_password_without_digit_is_invalid():
    assert is_valid_password("abcdefgh") is False


def test_password_with_spaces_is_invalid():
    assert is_valid_password("factoria 5") is False


def test_good_password_is_valid():
    assert is_valid_password("factoria5") is True
