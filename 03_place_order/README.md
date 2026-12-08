# Un *fake* para los emails 📧

`place_order` envía un email de confirmación.
En un test **no** queremos enviar emails de verdad.

**Truco:** el "enviador de emails" entra como **parámetro** (igual que la hora).
En el test le pasamos un `FakeEmailSender` que solo apunta lo que habría enviado.

```bash
cd 03_place_order
pytest -v
```
