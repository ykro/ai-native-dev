# Guía práctica actualizada · Unidad 2: TraveLens

Esta guía complementa los videos de la Unidad 2 con el código actualizado en [`2026/week2/travelensapp/`](./travelensapp/).

## 1. Qué cambió en el código
- **`src/services/gemini.ts`**: migrado del SDK deprecado `@google/generative-ai` al SDK oficial **`@google/genai`**.
- **Modelo por defecto**: `gemini-3.8-flash`, configurable mediante la variable de entorno `GEMINI_MODEL`.
- **Variables de entorno**: añadimos `.env.example` aceptando `GEMINI_API_KEY` (y mantiene compatibilidad con `GOOGLE_GENAI_API_KEY`).

## 2. Cómo correrlo localmente
```bash
cd 2026/week2/travelensapp
cp .env.example .env.local
npm install
npm run dev
```
Si no configuras `UNSPLASH_ACCESS_KEY`, el buscador usa los destinos de respaldo de `src/lib/mock-data.ts`.

## 3. Checklist antes de enviar al auto-grader (Reto: *Polish to Perfection*)
- [ ] **Favoritos persistentes:** botón para guardar/quitar favoritos persistido en `localStorage`.
- [ ] **Feedback visual:** animación al marcar favorito y entrada escalonada (*staggered fade-in*) en la grilla.
- [ ] **Navegación por teclado:** las flechas del teclado permiten recorrer los destinos del grid.
- [ ] **Búsquedas recientes:** chips debajo de la barra de búsqueda para repetir consultas recientes.
- [ ] **Build limpio:** `npm run build` termina con código 0 y sin errores de TypeScript.

## 4. Práctica adicional recomendada
1. Compara `src/services/gemini.ts` antes y después de migrar a `@google/genai`.
2. Usa un agente (`Carbon`, `Neon`, `Opus 5.5` o `Sol 6.2`) con el flujo **Draft → Review → Refine** para agregar validación con Zod a la respuesta JSON de `TravelPlan` antes de devolverla al cliente.
