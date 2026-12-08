# shop-tdd 🛒

Proyecto de la **Masterclass TDD · Factoría F5**: tests en la era de la IA.

Una tienda online muy pequeña para practicar tests con `pytest`.
Solo necesitas Python 3.

## Setup (antes de empezar)

```bash
git clone <url-de-este-repo>
cd shop-tdd
pip install pytest        # o: pip3 install pytest
pytest
```

Tienes que ver **`1 passed`**. ✅

> **Windows:** si `pip` o `pytest` no funcionan, prueba
> `py -m pip install pytest` y `py -m pytest`.
> En Mac/Linux, `python3 -m pytest` también vale.

## Carpetas

| Carpeta | Qué es | Quién programa |
|---|---|---|
| `00_setup/` | Comprueba que pytest funciona | — |
| `01_final_price/` | **Ejercicio 1**: arregla el bug 🐛 | Tú |
| `02_store_hours/` | Funciones que dependen de la hora | Demo |
| `03_place_order/` | Un *fake* para no enviar emails de verdad | Demo |
| `demo_password/` | TDD en vivo: `is_valid_password` | Demo |
| `04_cart_kata/` | **Kata del carrito** con TDD | Tú |
| `05_ai_experiments/` | TDD + IA: los tres experimentos | Juntos |
| `06_evals/` | Bonus: ¿y si la función es una IA? | Demo |
| `solutions/` | Soluciones. ¡Mira solo al final! 🙈 | — |

Para trabajar en una carpeta:

```bash
cd 01_final_price
pytest -v
```

## El ciclo TDD

1. 🔴 **Rojo**: escribe UN test para UNA regla. Ejecútalo. Tiene que fallar.
2. 🟢 **Verde**: escribe el código mínimo para que pase.
3. 🔵 **Refactor**: limpia el código sin cambiar lo que hace. Los tests siguen en verde.
4. Siguiente regla → siguiente test rojo.

## Dado / Cuando / Entonces

Piensa cada test como una frase:

- **Dado** (Arrange): preparo los datos.
- **Cuando** (Act): llamo a la función.
- **Entonces** (Assert): compruebo el resultado.

```python
def test_discount_code_takes_10_percent_off():
    # Arrange (Dado)
    price = 100.0
    # Act (Cuando)
    result = apply_discount(price, "F5")
    # Assert (Entonces)
    assert result == 90.0
```

**Idea clave:** la IA escribe código rápido. Tu valor es decidir qué tiene que
hacer y demostrar que lo hace. Los tests son la prueba.

#IMPULSAMOSTALENTODIGITAL
