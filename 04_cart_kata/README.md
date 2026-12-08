# Kata del carrito 🛒

Una *kata* es un ejercicio pequeño para **practicar la técnica**, no para terminar.

```python
calculate_total(items, discount_code=None)

items = [{"price": 2.5, "quantity": 4}]
```

## Reglas

1. Carrito vacío → `0` ✅ *(ya hecho)*
2. Precio × cantidad
3. Varios productos se suman
4. Código `"F5"` → 10% menos
5. ⭐ Extra: envío gratis desde 50 €; si no, 4,99 €
6. ⭐ Extra: cantidad negativa → `ValueError`

## Cómo

- **UNA** regla → un test 🔴 → código mínimo 🟢 → siguiente regla.
- No escribas todos los tests de golpe.
- Ejecuta `pytest -v` en cada paso, aunque parezca obvio.

### Plan A · en parejas (ping-pong 🏓)
Una persona escribe el test rojo, la otra lo pone en verde y escribe el siguiente test rojo. Cambiad.

### Plan B · sin salas (solo + mob 👥)
2 min tú solo: test rojo para la regla. Después un voluntario comparte y lo ponemos en verde entre todos.

## ¿Te pierdes?

Cada carpeta `step_N/` tiene el código y los tests **después** de la regla N.

```bash
cd step_3
pytest -v
```

## Ojo con los decimales

```python
>>> 0.1 + 0.2
0.30000000000000004
```

Usa `round(total, 2)` en el código o `pytest.approx` en el test:

```python
assert calculate_total(items) == pytest.approx(0.3)
```
