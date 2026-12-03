# Guía práctica actualizada · Unidad 4: TraderPulse

Esta guía complementa los videos de la Unidad 4 con el código actualizado en [`2026/week4/traderpulse/`](./traderpulse/).

## 1. Qué cambió en el código
- **`backend/services/ai_service.py`**: actualizado a **`gemini-3.8-flash`** (vía `GEMINI_MODEL` en `backend/config.py`) con salida JSON estructurada usando `response_schema=SentimentAnalysis` (Pydantic) y fallback limpio cuando no hay `GEMINI_API_KEY`.
- **`docker-compose.yml` y Dockerfiles de frontend**: corregido el conflicto de `node:18-alpine` y unificados en **`node:22-alpine`** (requerido por Next.js 16 y Vitest).
- **Variables de entorno**: añadimos `backend/.env.example` en `traderpulse` y reemplazamos el `.env` versionado en `front-back-boilerplate/backend` por `.env.example`. En `front-back-boilerplate` copia `cp .env.example .env` antes de correr el backend o `pytest`. En `traderpulse` el `.env` es opcional: sin `GEMINI_API_KEY` el API devuelve sentimiento de demostración.
- **`backend/Dockerfile`**: ahora es multi-stage, corre como usuario sin privilegios (`appuser`) y arranca `backend.main:app` en el puerto 8080 (Cloud Run).
- **CI**: `traderpulse/.github/workflows/ci.yml` corre lint, pruebas y build del frontend, y `pytest` del backend. GitHub solo lo ejecuta si `.github/` queda en la raíz de tu repositorio.
- **Frontend**: `next` y `eslint-config-next` suben a 16.5.0, `npm test` corre Vitest y `TickerTape.test.tsx` simula el API con `fetch` en vez de depender del backend.

## 2. Cómo correrlo localmente
Opción A — Docker Compose:
```bash
cd 2026/week4/traderpulse
docker compose up --build
```
Opción B — Local en dos terminales:
```bash
# Terminal 1: Backend FastAPI (siempre desde traderpulse/, no desde backend/)
cd 2026/week4/traderpulse
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
cp backend/.env.example backend/.env   # opcional: agrega tu GEMINI_API_KEY
uvicorn backend.main:app --reload --port 8000

# Con uv, en lugar de las líneas de venv y pip:
#   uv venv && uv pip install -r backend/requirements.txt

# Terminal 2: Frontend Next.js
cd 2026/week4/traderpulse/frontend
npm install
npm run dev
```

## 3. Checklist antes de enviar al auto-grader (Reto: *Gamification*)
El repositorio ya trae `GET /api/v1/gamification/status` y el componente `GamificationSidebar`. Hoy el endpoint devuelve **datos simulados** (siempre 1250 puntos, nivel «Intermedio» y las mismas tres insignias). El reto es volverlo real:

- [ ] **Backend:** `GET /api/v1/gamification/status` calcula el XP a partir de los análisis que hace el usuario (cada análisis de sentimiento suma XP) y devuelve nivel, XP, progreso y badges.
- [ ] **Badge:** al llegar a 5 análisis se desbloquea la insignia «Bull Market Expert».
- [ ] **Frontend:** `GamificationSidebar` muestra el nivel, la barra de progreso y las insignias desbloqueadas, y se actualiza cuando el usuario analiza un símbolo.
- [ ] **Toast:** aparece un toast de Sonner con «XP Gained!» después de cada análisis.
- [ ] **Integración limpia:** el dashboard carga precios, gráfico (`MarketChart`), sentimiento (`SentimentWidget`) y gamificación sin errores en consola.
- [ ] **Tests y build:** en `frontend`, `npm run lint`, `npm test` y `npm run build` pasan; en `traderpulse/`, `pytest backend` pasa.

## 4. Práctica adicional recomendada
1. Define un contrato compartido entre FastAPI (Pydantic) y Next.js (TypeScript) para el nuevo endpoint de gamificación.
2. Usa un modelo rápido (`Gemini 4 Hydrogen` o `gemini-3.8-flash`) para clasificar titulares de noticias financieras en tiempo real y un modelo de frontera (Gemini 4 Neon, Gemini 4 Argon, Claude Opus 5.5 o GPT-6.2 Sol) para auditar el `Dockerfile` y las variables de entorno antes de desplegar a Cloud Run y Vercel.
