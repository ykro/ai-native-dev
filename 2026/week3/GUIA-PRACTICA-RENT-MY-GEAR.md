# Guía práctica actualizada · Unidad 3: Rent-My-Gear

Esta guía complementa los videos de la Unidad 3 con el código actualizado en [`2026/week3/rent-my-gear/`](./rent-my-gear/).

## 1. Qué cambió en el código
- **`src/services/imageService.ts`**: migrado de `@google/generative-ai` a **`@google/genai`**.
- **Modelo de imagen**: reemplazamos `gemini-2.0-flash-exp` (retirado) por **`gemini-nano-banana-2.1`**, configurable con `GEMINI_IMAGE_MODEL` en `.env.local`.
- **`.env.example`**: documenta `GEMINI_IMAGE_MODEL=gemini-nano-banana-2.1` junto con las variables de GCS y API key.

## 2. Cómo correrlo y probarlo localmente
```bash
cd 2026/week3/rent-my-gear
cp .env.example .env.local
npm install
npm run test:run
npm run dev
```

## 3. Checklist antes de enviar al auto-grader (Reto: *Smart Insurance* con TDD)
- [ ] Existe una opción clara para activar/desactivar **Smart Insurance** en el flujo de renta (`RentalFlow`).
- [ ] Regla de negocio exacta: **20 %** de cargo adicional para equipo de fotografía (`fotografia-video`) y **10 %** para el resto de categorías.
- [ ] El desglose de precio (`PriceSummary`) muestra subtotal, seguro (cuando aplica) y total actualizado en tiempo real.
- [ ] Pruebas unitarias y de componentes cubriendo ambos porcentajes, desactivación y casos borde (`npm run test:run` en verde).
- [ ] `npm run build` compila sin errores.

## 4. Práctica adicional recomendada
1. Pide a un modelo orientado a razonamiento (`Argon`, `Neon`, `Opus 5.5` o `Sol 6.2`) que escriba primero los tests fallidos (fase **Red**) para un descuento por renta semanal (> 7 días) compatible con Smart Insurance.
2. Ejecuta `npm run test:run` para confirmar que fallan por la razón correcta antes de implementar la lógica (fase **Green**).
