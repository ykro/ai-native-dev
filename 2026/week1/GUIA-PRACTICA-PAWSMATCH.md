# Guía práctica actualizada · Unidad 1: PawsMatch

Esta guía complementa los videos de la Unidad 1 con el estado actual del código en [`2026/week1/pawsmatch/`](./pawsmatch/).

## 1. Qué cambió en el código
- **`pawsmatch/app`**: corre sobre React 19, Vite 8, Tailwind CSS 4 y Vitest 5.
- **`pawsmatch/asset-generation/main.py`**: usa `google-genai` con `gemini-3.8-flash` (configurable con `GEMINI_MODEL`) y salida JSON validada por esquema Pydantic (`response_schema=list[PetProfile]`), eliminando la limpieza manual de bloques Markdown.

## 2. Cómo correrlo localmente
```bash
cd 2026/week1/pawsmatch/app
npm install
npm run dev
```
Necesitas Node 20.9+ (recomendado 22) y [`uv`](https://docs.astral.sh/uv/). Para regenerar perfiles con IA (opcional):
```bash
cd 2026/week1/pawsmatch/asset-generation
GEMINI_API_KEY=tu_clave uv run main.py
```

## 3. Checklist antes de enviar al auto-grader
- [ ] El repositorio compila sin errores (`npm run build`).
- [ ] Se muestran tarjetas de mascotas con nombre, foto y biografía.
- [ ] Existen acciones funcionales para aprobar (like/adoptar) y descartar (pass/siguiente), actualizando el estado de la pila.
- [ ] Al aprobar una mascota aparece una confirmación clara de adopción.
- [ ] El usuario nunca queda sin salida: la pila se rellena sola (como en la demo) o, si se puede acabar, la interfaz muestra un estado vacío limpio con opción de reiniciar.
- [ ] Las mascotas vienen de Dog CEO API combinadas con el JSON local, con pre-fetch para que no haya carga entre swipes.
- [ ] Tu app usa React (Vite o Next.js): el auto-grader renderiza tu componente raíz. Una versión en Vue o Svelte sirve como práctica extra, pero no se puede calificar.

## 4. Práctica adicional recomendada
1. Pide a tu agente (con `Gemini 4 Neon`, `Gemini 4 Carbon`, `Claude Opus 5.5` o `GPT-6.2 Sol`) que agregue un filtro por energía o tamaño usando un contrato de tipos explícito en `src/types/pet.ts`.
2. Exige que escriba pruebas unitarias en `vitest` **antes** de modificar `usePetStack.ts`.
3. Corre `npm test` (pasa aunque todavía no tengas pruebas) y `npm run build` para verificar que no queden errores de TypeScript.
