def calculate_final_price(price, discount_code):
    VAT = 0.21
    price = price * (1 + VAT)
    if discount_code == "WELCOME":
        price = price - 10
    return round(price, 2)
