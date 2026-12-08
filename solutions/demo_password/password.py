def is_valid_password(password):
    long_enough = len(password) >= 8
    has_digit = any(c.isdigit() for c in password)
    no_spaces = " " not in password
    return long_enough and has_digit and no_spaces
