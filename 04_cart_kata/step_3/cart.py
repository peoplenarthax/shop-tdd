def calculate_total(items, discount_code=None):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return round(total, 2)
