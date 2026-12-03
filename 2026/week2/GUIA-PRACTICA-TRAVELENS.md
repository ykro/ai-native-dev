# Guía práctica actualizada · Unidad 2: TraveLens

Esta guía complementa los videos de la Unidad 2 con el código actualizado en [`2026/week2/travelensapp/`](./travelensapp/).

## 1. Qué cambió en el código
- **`src/services/gemini.ts`**: migrado del SDK deprecado `@google/generative-ai` al SDK oficial **`@google/genai`**.
- **Modelo por defecto**: `gemini-3.8-flash`, configurable mediante la variable de entorno `GEMINI_MODEL`.
- **Variables de entorno**: añadimos `.env.example` con `GEMINI_API_KEY`, `GEMINI_MODEL` y `UNSPLASH_ACCESS_KEY`.
- **Pruebas y Node**: el proyecto trae Vitest + Testing Library (`npm test`) y pide Node 20.9 o superior (recomendado 22, ver `.nvmrc`).
- **Dependencias**: Next.js y `eslint-config-next` subieron a 16.5.0 para corregir una vulnerabilidad crítica.

## 2. Cómo correrlo localmente
```bash
cd 2026/week2/travelensapp
cp .env.example .env.local   # pega tu GEMINI_API_KEY en .env.local
npm install
npm run dev
```
Si no configuras `UNSPLASH_ACCESS_KEY`, el buscador usa los destinos de respaldo de `src/lib/mock-data.ts`. Sin `GEMINI_API_KEY` la app abre, pero el panel de IA muestra «¡Ups! Nuestros guías virtuales están ocupados»: es el síntoma de una llave faltante o inválida, no un error de tu código. Consigue una llave en [Google AI Studio](https://aistudio.google.com/apikey).

## 3. Checklist antes de enviar al auto-grader (Reto: *Polish to Perfection*)
- [ ] **Favoritos persistentes:** botón para guardar/quitar favoritos persistido en `localStorage`.
- [ ] **Feedback visual:** animación al marcar favorito y entrada escalonada (*staggered fade-in*) en la grilla.
- [ ] **Navegación por teclado:** las flechas del teclado permiten recorrer los destinos del grid.
- [ ] **Búsquedas recientes:** chips debajo de la barra de búsqueda para repetir consultas recientes.
- [ ] **Pruebas:** `npm test` pasa (`npm run lint` también).
- [ ] **Build limpio:** `npm run build` termina con código 0 y sin errores de TypeScript.

## 4. Práctica adicional recomendada
1. Compara `src/services/gemini.ts` antes y después de migrar a `@google/genai`.
2. Lee `AGENTS.md` en la raíz de `travelensapp/`: resume la estructura y los comandos del proyecto, y es lo que un agente lee antes de tocar el código.
3. Usa un agente (`Gemini 4 Carbon`, `Gemini 4 Neon`, `Claude Opus 5.5` o `GPT-6.2 Sol`) con el flujo **Draft → Review → Refine** para agregar validación con Zod (instálalo con `npm install zod`) a la respuesta JSON de `TravelPlan` antes de devolverla al cliente.
