FREE_SHIPPING_FROM = 50
SHIPPING_COST = 4.99


def calculate_total(items, discount_code=None):
    if not items:
        return 0
    subtotal = 0
    for item in items:
        if item["quantity"] < 0:
            raise ValueError("Quantity cannot be negative")
        subtotal += item["price"] * item["quantity"]
    if discount_code == "F5":
        subtotal = subtotal * 0.9
    if subtotal < FREE_SHIPPING_FROM:
        subtotal += SHIPPING_COST
    return round(subtotal, 2)
