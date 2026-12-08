# The AI "improved" cart.py: same behaviour, different code.
# Try it: cp cart_v2.py cart.py && pytest -v


def calculate_total(items, discount_code=None):
    total = sum(i["price"] * i["quantity"] for i in items)
    if discount_code == "F5":
        total *= 0.9
    return round(total, 2)
