import json
import random

TEMPLATES = [
    "{name}: comodidad para todo el día. Perfectas para la ciudad.",
    "Descubre las {name}, ligeras y resistentes.",
    "Las {name} combinan estilo y comodidad en cada paso.",
]


def generate_product_description(product):
    """Pretends to be an LLM: the answer changes on every call."""
    text = random.choice(TEMPLATES).format(name=product["name"])
    return json.dumps({"text": text})
