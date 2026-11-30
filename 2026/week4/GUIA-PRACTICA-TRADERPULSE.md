# Guía práctica actualizada · Unidad 4: TraderPulse

Esta guía complementa los videos de la Unidad 4 con el código actualizado en [`2026/week4/traderpulse/`](./traderpulse/).

## 1. Qué cambió en el código
- **`backend/services/ai_service.py`**: actualizado a **`gemini-3.8-flash`** (vía `GEMINI_MODEL` en `backend/config.py`) con salida JSON estructurada usando `response_schema=SentimentAnalysis` (Pydantic) y fallback limpio cuando no hay `GEMINI_API_KEY`.
- **`docker-compose.yml` y Dockerfiles de frontend**: corregido el conflicto de `node:18-alpine` y unificados en **`node:22-alpine`** (requerido por Next.js 16 y Vitest).
- **Variables de entorno**: añadimos `backend/.env.example` en `traderpulse` y reemplazamos el `.env` versionado en `front-back-boilerplate/backend` por `.env.example`.

## 2. Cómo correrlo localmente
Opción A — Docker Compose:
```bash
cd 2026/week4/traderpulse
docker compose up --build
```
Opción B — Local en dos terminales:
```bash
# Terminal 1: Backend FastAPI
cd 2026/week4/traderpulse/backend
cp .env.example .env
pip install -r requirements.txt
cd .. && uvicorn backend.main:app --reload --port 8000

# Terminal 2: Frontend Next.js
cd 2026/week4/traderpulse/frontend
npm install
npm run dev
```

## 3. Checklist antes de enviar al auto-grader (Reto: *Gamification*)
- [ ] **Backend:** endpoint `/api/v1/gamification` activo devolviendo nivel, XP, progreso y badges.
- [ ] **Frontend:** `GamificationSidebar` muestra el nivel del usuario, barra de progreso y badges desbloqueados.
- [ ] **Integración limpia:** el dashboard carga precios, gráfico (`MarketChart`), sentimiento (`SentimentWidget`) y gamificación sin errores en consola.
- [ ] **Tests y build:** `npm run build` en frontend y `pytest` en backend pasan sin errores.

## 4. Práctica adicional recomendada
1. Define un contrato compartido entre FastAPI (Pydantic) y Next.js (TypeScript) para el nuevo endpoint de gamificación.
2. Usa un modelo rápido (`Hydrogen` o `gemini-3.8-flash`) para clasificar titulares de noticias financieras en tiempo real y un modelo de frontera (`Neon`, `Argon`, `Opus 5.5` o `Sol 6.2`) para auditar el `Dockerfile` y las variables de entorno antes de desplegar a Cloud Run y Vercel.
