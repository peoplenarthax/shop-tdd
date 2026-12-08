def calculate_total(cart):
    return round(sum(item["price"] * item["quantity"] for item in cart), 2)


def checkout(cart, email, payment, email_sender):
    total = calculate_total(cart)
    response = payment.charge(total)
    if response["status"] != "ok":
        return "payment_failed"
    email_sender.send(email, "Order confirmed")
    return "ok"
