**Objective:**
Deploy the **TraderPulse** SaaS to production. The backend (FastAPI + Python 3.12-slim) will run on **Google Cloud Run**, pulling sensitive credentials from **Google Secret Manager**. The frontend (Next.js 16) will be hosted on **Vercel** (or Cloud Run as fallback).

**Technical Specs:**

*   **Backend:** Python 3.12-slim
*   **Market Data:** Yahoo Finance (`yfinance`). **No API Key required**.
*   **AI:** Gemini 3.8 Flash. Requires `GEMINI_API_KEY`.
*   **Security:** Google Secret Manager (GSM) for `GEMINI_API_KEY`.
*   **Frontend:** Next.js 16.

**Step 1: Google Secret Manager Setup**

1.  **Secret Creation:** Create one secret in GSM: `traderpulse-gemini-key`.
    *   *Note: `yfinance` does not require a secret.*
2.  **Permissions:** Ensure the Cloud Run Service Account has the "Secret Manager Secret Accessor" role.
3.  **Deployment Instruction:** When deploying the container to Cloud Run, **mount** this secret as an environment variable (`GEMINI_API_KEY`) so the FastAPI code can read it via Pydantic Settings/Os.env.

**Step 2: Backend Deployment (Cloud Run)**

1.  **Build & Push:** Build the Docker image (Python 3.12-slim) and push it to Google Artifact Registry.
2.  **Cloud Run Deploy:**
    *   Service name: `traderpulse-api`.
    *   Region: Select nearest.
    *   Resources: 512MiB RAM / 1 CPU.
    *   Secrets: Map GSM secret `traderpulse-gemini-key` to environment variable `GEMINI_API_KEY`.
    *   Flag: `--allow-unauthenticated`.

**Step 3: Frontend Deployment (Vercel)**

1.  **Configuration:** Set `NEXT_PUBLIC_API_URL` to the URL provided by Cloud Run.
2.  **Deployment:** Run `vercel --prod`.

**Step 4: CORS Final Sync**

1.  **Final Loop:** Once Vercel provides the production domain, update the Cloud Run environment variable `CORS_ORIGINS` (TraderPulse) to that domain to lock down the CORS policy. In `front-back-boilerplate` the variable is `FRONTEND_URL`.

**Step 5: Smoke Test Documentation**

1.  Verify the API responds on Cloud Run: `GET /` returns `{"message": "TraderPulse API is running"}` (`/api/v1/health` exists only in `front-back-boilerplate`).
2.  Verify the Frontend-Backend-AI handshake on the Vercel URL.