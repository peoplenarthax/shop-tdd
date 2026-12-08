# Funciones que dependen de la hora ⏰

`store_before.py` llama a `datetime.now()` por dentro.
¿Cómo testeas que la tienda cierra los domingos... si hoy es jueves?

**Truco:** pasa la hora como **parámetro**. Mira `store.py`.
Ahora el test decide qué día y qué hora es.

Misma entrada → misma salida. Siempre.

```bash
cd 02_store_hours
pytest -v
```
