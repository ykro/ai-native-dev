---
name: agregar-mascota
description: Agrega una mascota nueva a app/src/data/pets.json de PawsMatch con id consecutivo y una bio de tres líneas en el formato del proyecto, y la verifica con el validador. Úsala cuando alguien pida agregar, crear o sumar una mascota a PawsMatch.
---

# Agregar una mascota a PawsMatch

El archivo de datos es `app/src/data/pets.json`, una lista de objetos con `id`, `name` y `bio`.

## Pasos

1. Lee `app/src/data/pets.json` completo. Anota el último `id` y los nombres que ya existen.
2. Abre `references/formato-bio.md` y redacta la biografía siguiendo esa guía de tono y los ejemplos.
3. Agrega la mascota al final de la lista con el id siguiente al último. No cambies ninguna otra entrada.
4. Corre el validador desde la raíz del proyecto:

   ```bash
   python3 .claude/skills/agregar-mascota/scripts/validar_mascotas.py app/src/data/pets.json
   ```

5. Si el validador falla, lee cada línea del mensaje, corrige solo lo que señala y vuelve a correrlo.
6. Da el trabajo por terminado únicamente cuando el validador diga `OK`. Entrega el texto que imprimió.

## Reglas que el validador comprueba

- JSON válido; ids enteros, únicos y consecutivos desde 1.
- Nombre no vacío y sin repetirse.
- Bio de exactamente tres líneas separadas por salto de línea (`\n`), cada una de 20 a 110 caracteres.
- Sin emojis y sin los textos «Lorem» ni «TODO».

## Límites

- Edita solo `app/src/data/pets.json`. No toques el código de la app ni las imágenes.
- No inventes datos que no te dieron: usa solo el nombre y los rasgos del pedido.
