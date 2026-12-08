class SmtpEmailSender:
    """The real one. Tests never use it."""

    def send(self, to, subject):
        raise NotImplementedError("Here we would talk to a real email server")


def place_order(cart, email, email_sender):
    if not cart:
        raise ValueError("Cart is empty")
    total = sum(item["price"] * item["quantity"] for item in cart)
    email_sender.send(email, "Order confirmed")
    return round(total, 2)
