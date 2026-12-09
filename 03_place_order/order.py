import os
import smtplib
from email.message import EmailMessage

SMTP_USER = os.environ.get("SMTP_USER")
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD")


class SmtpEmailSender:  # the real one
    def send(self, to, subject):
        msg = EmailMessage()
        msg["To"], msg["Subject"] = to, subject
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)


def place_order(cart, email, email_sender):
    if not cart:
        raise ValueError("Cart is empty")
    total = sum(i["price"] * i["quantity"] for i in cart)
    email_sender.send(email, "Order confirmed")
    return round(total, 2)
