# Guía práctica actualizada · Unidad 3: Rent-My-Gear

Esta guía complementa los videos de la Unidad 3 con el código actualizado en [`2026/week3/rent-my-gear/`](./rent-my-gear/).

## 1. Qué cambió en el código
- **`src/services/imageService.ts`**: migrado de `@google/generative-ai` a **`@google/genai`**.
- **Modelo de imagen**: reemplazamos `gemini-2.0-flash-exp` (retirado) por **`gemini-nano-banana-2.1`**, configurable con `GEMINI_IMAGE_MODEL` en `.env.local`.
- **Imágenes sin llave ni bucket**: el carrusel de la portada ahora genera las imágenes que faltan (antes se quedaba en «Cargando imagen…»). Puedes usar Vertex AI con tus credenciales de gcloud en lugar de `NANO_BANANA_API_KEY`, y sin `GCS_BUCKET_NAME` las imágenes se guardan en `public/generated-images/`. Las dos imágenes del catálogo que apuntaban a un bucket sin acceso (`gear-016` y `gear-017`) ahora se generan al abrirlas.
- **`.env.example`**: documenta `GEMINI_IMAGE_MODEL=gemini-nano-banana-2.1` junto con las variables de GCS y API key.
- **Dependencias**: `next` y `eslint-config-next` en 16.5.0, `vitest` con `@vitest/coverage-v8` en 4.1.12 (para que funcione `npm run test:coverage`), `@google-cloud/storage` 9 (sin vulnerabilidades en `npm audit`) y Node 22 o superior (`engines` en `package.json` y `.nvmrc`).

## 2. Cómo correrlo y probarlo localmente
```bash
cd 2026/week3/rent-my-gear
cp .env.example .env.local
npm install
npm run test:run
npm run dev
```
El repo trae 61 tests y pasan todos. Para ver la cobertura corre `npm run test:coverage`: el repo de partida reporta cerca de 19 % en total (`src/lib/date-utils.ts` llega a 88.6 %).

## 3. Qué ya existe y qué construyes tú (Reto: *Smart Insurance* con TDD)
El repo incluye una solución de referencia. Intenta el reto primero y compara después.

**Ya existe en `rent-my-gear/`:**
- `mcp_server.py`: servidor MCP de ejemplo con `cotizar_reserva` y `auditar_catalogo`. Ya aplica la tasa de seguro en Python (20 % para `fotografia-video`, 10 % para el resto) y trae `dry_run=True` por defecto. Pruébalo con `python3 mcp_server.py --self-test`.
- `hooks/pre_commit_check.py`: verifica las reglas de negocio y corre el autotest del servidor MCP. Con `--with-vitest` también corre `npm run test:run`.
- `getInsuranceRateForCategory` y `calculateInsuranceFee` en `src/lib/date-utils.ts`, y la línea de seguro en `PriceSummary.tsx`. Aplican el cargo siempre; no hay opción para quitarlo.

**Lo construyes tú en tu app:**
- La lógica en TypeScript, escrita con TDD: primero los tests que fallan, después el código.
- La opción para activar o desactivar el seguro en el flujo de renta (`RentalFlow`).
- El desglose de precio que se actualiza al activar o desactivar el seguro.

El servidor MCP muestra la misma regla en Python. No reemplaza tu lógica en TypeScript ni tu interfaz.

### Checklist antes de enviar al auto-grader
- [ ] Existe una opción clara para activar/desactivar **Smart Insurance** en el flujo de renta (`RentalFlow`).
- [ ] Regla de negocio exacta: **20 %** de cargo adicional sobre el subtotal para equipo de fotografía (`fotografia-video`) y **10 %** para el resto de categorías.
- [ ] El desglose de precio (`PriceSummary`) muestra subtotal, seguro (cuando aplica) y total actualizado en tiempo real.
- [ ] Pruebas unitarias y de componentes cubriendo ambos porcentajes, desactivación y edge cases (`npm run test:run` en verde).
- [ ] `npm run test:coverage` muestra 100 % en el código que agregaste o cambiaste.
- [ ] `npm run build` compila sin errores.

## 4. Práctica adicional recomendada
1. Pide a un modelo orientado a razonamiento (`Gemini 4 Argon`, `Gemini 4 Neon`, `Claude Opus 5.5` o `GPT-6.2 Sol`) que escriba primero los tests fallidos (fase **Red**) para un descuento por renta semanal (> 7 días) compatible con Smart Insurance.
2. Ejecuta `npm run test:run` para confirmar que fallan por la razón correcta antes de implementar la lógica.
3. Implementa solo lo necesario para que pasen (fase **Green**) y limpia el código (fase **Refactor**).
