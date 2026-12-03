# AGENTS.md

Guía corta para agentes de código (y para ti) que trabajan en TraveLens.

## Qué es

App de Next.js 16 (App Router, TypeScript estricto) que muestra destinos de Unsplash en una grilla masonry y genera un itinerario de 3 días con Gemini. Toda la UI y las respuestas de la IA van en español.

## Comandos

```bash
npm install
npm run dev      # http://localhost:3000
npm run lint     # ESLint
npm test         # Vitest + Testing Library (vitest run)
npm run build    # Build de producción; debe terminar con código 0
```

Requiere Node 20.9 o superior (recomendado 22; ver `.nvmrc`).

## Variables de entorno (`.env.local`, plantilla en `.env.example`)

- `GEMINI_API_KEY`: llave de Gemini. Si falta, `/api/ai-plan` devuelve `{ plan: null }` y la UI muestra el mensaje de error.
- `GEMINI_MODEL`: opcional. Por defecto `gemini-3.8-flash`.
- `UNSPLASH_ACCESS_KEY`: opcional. Sin ella, la app usa `src/lib/mock-data.ts`.

## Estructura

- `src/app/page.tsx`: home (Server Component) con la grilla.
- `src/app/destination/[id]/page.tsx`: detalle del destino y panel de IA.
- `src/app/api/search/route.ts` (GET `?q=`): busca en Unsplash y devuelve `Destination[]`.
- `src/app/api/ai-plan/route.ts` (POST `{ destination, context? }`): devuelve `{ plan: TravelPlan | null }`.
- `src/services/unsplash.ts` y `src/services/gemini.ts`: acceso a APIs externas, solo desde el servidor. `gemini.ts` usa `@google/genai` y pide JSON.
- `src/components/features/`: componentes de la app (`SearchBar`, `MasonryGrid`, `AiTravelSidebar`, `TravelPlanPanel`).
- `src/components/ui/`: primitivas de shadcn/ui.

## Reglas del proyecto

- Alias `@/*` apunta a `src/*`.
- Estilos con Tailwind CSS v4; usa `cn()` de `src/lib/utils.ts` para combinar clases.
- Las llaves nunca llegan al navegador: las llamadas a Unsplash y Gemini pasan por las rutas de `src/app/api/`.
- La forma de `TravelPlan` está definida como interface en `src/services/gemini.ts`. Si la cambias, actualiza también el prompt y `TravelPlanPanel.tsx`.
- Las pruebas viven junto al componente (`*.test.tsx`). Antes de entregar corre `npm run lint`, `npm test` y `npm run build`.

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

<!-- BEGIN:nextjs-agent-upgrade -->

## Next.js upgrade reminders

Upgrade reminders emitted by this project's installed Next.js CLI during `next dev` or `next build` are part of the `experimental.agentUpgrade` workflow. Follow these reminders' instructions while respecting user instructions declining upgrades.

<!-- END:nextjs-agent-upgrade -->
