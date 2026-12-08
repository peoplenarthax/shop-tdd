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

## Experimento 2 · Tests que te ayudan a iterar

Con IA el código cambia muchas veces. Un buen test **no** cambia cada vez que la IA reescribe el código:
solo se pone rojo cuando cambia **lo que hace**.

**Prompt A** (la IA ve el código)
```
Escribe tests para este código: <pega exp2/cart.py>
```

**Prompt B** (la IA ve las reglas)
```
Escribe un test por regla. Solo entradas y salidas, sin mirar funciones internas.
- Carrito vacío → 0
- Precio × cantidad
- Varios productos se suman
- Código "F5" → 10% menos
```

Compara con `exp2/test_brittle.py` (típico del prompt A) y `exp2/test_behavior.py` (prompt B):

- ❌ `test_brittle.py`: comprueba *cómo* está hecho (`_line_total`, cuántas llamadas) y repite la misma regla 3 veces.
- ✅ `test_behavior.py`: un test por regla, solo entrada → salida.

Ahora la IA "mejora" el código (mismo comportamiento):

```bash
cd exp2
pytest -v                  # 9 passed
cp cart_v2.py cart.py      # la IA refactoriza
pytest -v                  # 2 failed: solo los tests frágiles
cp cart_v1.py cart.py      # vuelve al original
```

El código sigue funcionando y aun así se rompen tests: eso es **ruido**. Te obliga a cambiar tests
cada vez que la IA itera, y acabas sin saber cuándo un rojo importa.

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
pytest -v     # 1 failed: el bug de "f5" (experimento 3)
```
