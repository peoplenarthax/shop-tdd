def calculate_final_price(price, discount_code):
    VAT = 0.21
    if discount_code == "WELCOME":
        price = price - 10  # first the discount...
    price = price * (1 + VAT)  # ...then the VAT
    return round(price, 2)
