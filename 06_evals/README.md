# Bonus · ¿Y si la función es una IA? 🧪

Una IA no responde siempre lo mismo, así que no puedes comprobar el texto exacto.
En su lugar compruebas **propiedades**: que sea JSON válido, que no sea muy largo,
que nombre el producto, que no se invente un precio...

Aquí `generate_product_description` es un *fake* que imita a un modelo de IA,
para que el test funcione sin conexión ni API keys.

En proyectos reales se usa un **dataset de ejemplos**, a veces **otra IA como juez**,
y se mide el **% de aprobados**. Herramientas: pytest, promptfoo, DeepEval.

```bash
cd 06_evals
pytest -v
```
