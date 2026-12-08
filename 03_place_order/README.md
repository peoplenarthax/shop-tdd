# Dobles de test: fake, stub y mock 🎭

`place_order` envía un email, `shipping_cost` llama a la API de una empresa de envíos
y `checkout` cobra con una pasarela de pago. En un test **no** queremos nada de eso de verdad.

**Truco:** esas piezas entran como **parámetro** (igual que la hora).
En el test pasamos una versión de mentira:

| Tipo | Qué hace | Aquí |
|---|---|---|
| **fake** | versión de mentira que funciona y apunta lo que le piden | `FakeEmailSender` (`fakes.py`) |
| **stub** | devuelve una respuesta preparada: un precio, un error… | `StubCarrier` (`test_shipping.py`) |
| **mock** | responde lo que le digas y comprueba cómo lo llamaste | `Mock()` (`test_checkout.py`) |

```bash
cd 03_place_order
pytest -v
```
