import json

import pytest

from description import generate_product_description

product = {"name": "Zapatillas F5", "price": 59.99}


@pytest.mark.parametrize("attempt", range(10))
def test_product_description(attempt):
    out = generate_product_description(product)
    data = json.loads(out)            # valid JSON
    assert len(data["text"]) <= 300   # length limit
    assert "Zapatillas F5" in data["text"]
    assert "€" not in data["text"]    # no invented price
