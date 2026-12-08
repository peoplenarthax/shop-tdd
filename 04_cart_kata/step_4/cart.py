def calculate_total(items, discount_code=None):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    if discount_code == "F5":
        total = total * 0.9
    return round(total, 2)
