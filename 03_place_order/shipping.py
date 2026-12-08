class CarrierDown(Exception):
    """The shipping company's API is not answering."""


def shipping_cost(total, carrier):
    if total >= 50:
        return 0
    try:
        return carrier.quote(total)
    except CarrierDown:
        return 4.99  # backup price
