# Ejercicio 1 · Arregla el bug 🐛

**Regla:** el código `WELCOME` quita **10 €** **antes** de aplicar el IVA (21%).

```bash
cd 01_final_price
pytest -v
```

Verás `1 failed, 1 passed`. Lee la salida de pytest:

- ¿Qué test falla?
- ¿Qué valor **esperaba** y qué valor **obtuvo**?

Arregla `final_price.py` (¡no el test!) hasta ver `2 passed`.

Extra: añade un test para un precio sin código de descuento.
