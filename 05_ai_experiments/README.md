# TDD + IA · tres experimentos 🤖

## Experimento 1 · La IA se inventa las reglas

Prueba los dos prompts con tu asistente de IA favorito y compara.

**Prompt A**
```
Hazme una función que calcule el total del carrito con descuentos y envío.
```

**Prompt B**
```
Dado un carrito de 40 €
Cuando aplico "F5"
Entonces el subtotal es 36 €

Dado un subtotal ≥ 50 €
Entonces el envío es gratis
Si no, el envío cuesta 4,99 €
```

Pregunta: un carrito de 55 € con `F5` → 49,50 €. **¿Paga envío?**
La regla no lo dice. Encontrar ese hueco es trabajo humano.

## Experimento 2 · ¿Quién testea a quién?

`discount.py` tiene un bug: `"f5"` en minúsculas no tiene descuento. 😬

**Prompt A** (la IA ve el código)
```
Escribe tests para este código: <pega discount.py>
```

**Prompt B** (la IA solo ve la regla)
```
Dado 100 € y el código "f5" o "F5"
Entonces pago 90 €. Escribe los tests.
```

¿Cuál de los dos tests encuentra el bug?

## Experimento 3 · La trampa del verde

Pide a la IA: *"haz que pasen los tests"*. Hay tres formas de conseguir verde:

| | Cambio | ¿Lo aceptas? |
|---|---|---|
| A | `code.upper() == "F5"` | ✅ arregla el código |
| B | `assert result == 100` | ❌ cambia lo esperado |
| C | `@pytest.mark.skip` | ❌ se salta el test |

Verde ≠ correcto. Revisa siempre **por qué** cambió un test.

```bash
cd 05_ai_experiments
pytest -v     # 1 failed: el bug de "f5"
```
