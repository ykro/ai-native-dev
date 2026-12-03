---
marp: true
size: 16:9
paginate: true
math: mathjax
footer: 'AI Native Dev · Week 4 · Delivery & The Future · @adriancs.tech'
style: |
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap');

  :root {
    --paper: #F8F7F4;
    --paper-deep: #EFECE6;
    --ink: #141820;
    --ink-soft: #3F4451;
    --muted: #6B7280;
    --accent: #4338CA;
    --accent-soft: #EEF2FF;
    --rule: #E2DFD7;
    --code-bg: #141820;
  }

  section {
    background-color: var(--paper);
    color: var(--ink);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    font-size: 24px;
    line-height: 1.48;
    padding: 60px 76px 76px;
    justify-content: flex-start;
  }

  section::after {
    font-family: 'JetBrains Mono', monospace;
    font-size: 15px;
    color: var(--muted);
    right: 76px;
    bottom: 28px;
  }

  footer {
    font-family: 'JetBrains Mono', monospace;
    font-size: 14px;
    color: var(--muted);
    left: 76px;
    bottom: 28px;
    letter-spacing: 0.03em;
  }

  h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 46px;
    font-weight: 700;
    letter-spacing: -0.03em;
    line-height: 1.08;
    color: var(--ink);
    margin: 0 0 22px 0;
    padding-left: 22px;
    border-left: 9px solid var(--accent);
  }

  h2 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 30px;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--ink);
    margin: 12px 0 12px 0;
  }

  h3 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 24px;
    font-weight: 600;
    color: var(--accent);
    margin: 10px 0 8px 0;
  }

  p {
    color: var(--ink-soft);
    margin: 0 0 14px 0;
  }

  strong {
    color: var(--ink);
    font-weight: 600;
  }

  a {
    color: var(--accent);
    text-decoration: none;
    border-bottom: 1.5px solid var(--accent);
  }

  ul, ol {
    margin: 6px 0 14px 0;
    padding-left: 26px;
  }

  li {
    margin-bottom: 8px;
    color: var(--ink-soft);
  }

  li::marker {
    color: var(--accent);
    font-weight: 700;
  }

  blockquote {
    background: #FFFFFF;
    border-left: 5px solid var(--accent);
    border-radius: 0 14px 14px 0;
    margin: 16px 0;
    padding: 16px 24px;
    color: var(--ink);
    box-shadow: 0 8px 24px rgba(20, 24, 32, 0.05);
  }

  blockquote p {
    margin: 0;
    color: var(--ink);
  }

  code {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8em;
    background: var(--paper-deep);
    color: var(--ink);
    padding: 2px 7px;
    border-radius: 6px;
  }

  pre {
    background: var(--code-bg);
    color: #F3F4F6;
    border-radius: 14px;
    padding: 18px 22px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 12px 28px rgba(20, 24, 32, 0.14);
    margin: 12px 0;
    overflow: hidden;
  }

  /* Syntax colors readable on the dark code background */
  pre code .hljs-string,
  pre code .hljs-regexp,
  pre code .hljs-meta .hljs-string,
  pre code .hljs-attr,
  pre code .hljs-symbol { color: #86EFAC; }
  pre code .hljs-keyword,
  pre code .hljs-selector-tag,
  pre code .hljs-built_in,
  pre code .hljs-literal { color: #F9A8D4; }
  pre code .hljs-number { color: #FCD34D; }
  pre code .hljs-title,
  pre code .hljs-title.function_,
  pre code .hljs-title.class_,
  pre code .hljs-name,
  pre code .hljs-type,
  pre code .hljs-section { color: #93C5FD; }
  pre code .hljs-comment,
  pre code .hljs-quote,
  pre code .hljs-meta { color: #9CA3AF; }
  pre code .hljs-variable,
  pre code .hljs-params,
  pre code .hljs-subst,
  pre code .hljs-attribute { color: #F3F4F6; }

  pre code {
    background: transparent;
    color: #F3F4F6;
    padding: 0;
    font-size: 16.5px;
    line-height: 1.45;
  }

  table {
    display: table;
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background: #FFFFFF;
    border: 1.5px solid var(--rule);
    border-radius: 14px;
    overflow: hidden;
    font-size: 20px;
    margin: 14px 0;
    box-shadow: 0 8px 24px rgba(20, 24, 32, 0.04);
  }

  th {
    background: #141820;
    color: #F8F7F4;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 600;
    padding: 12px 16px;
    text-align: left;
  }

  td {
    border-top: 1px solid var(--rule);
    padding: 11px 16px;
    color: var(--ink-soft);
    text-align: left;
  }

  tr:nth-child(even) td {
    background: #FAF9F6;
  }

  img {
    border-radius: 14px;
    box-shadow: 0 14px 34px rgba(20, 24, 32, 0.14);
  }

  /* Cover & Topic Dividers (Dark Ink Editorial) */
  section.lead {
    background: radial-gradient(circle at 86% 24%, rgba(67, 56, 202, 0.24) 0%, rgba(17, 21, 30, 0) 48%), #11151E;
    color: #F8F7F4;
    justify-content: center;
    padding: 76px 96px;
  }

  section.lead::before {
    content: "";
    display: block;
    width: 72px;
    height: 8px;
    background: var(--accent);
    border-radius: 4px;
    margin-bottom: 28px;
  }

  section.lead h1 {
    font-size: 72px;
    color: #F8F7F4;
    border-left: none;
    padding-left: 0;
    margin-bottom: 16px;
    line-height: 1.02;
  }

  section.lead h2 {
    font-size: 34px;
    color: var(--accent);
    margin: 0 0 22px 0;
  }

  section.lead h3, section.lead p {
    color: #B6BECC;
    font-size: 24px;
  }

  section.lead strong {
    color: #F8F7F4;
  }

  section.lead footer,
  section.lead::after {
    display: none;
  }

  /* Editorial Duel & Vector Diagram helpers */
  .duel {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 28px;
    margin-top: 18px;
  }
  .panel {
    border-radius: 16px;
    padding: 26px 30px;
  }
  .panel-muted {
    background: var(--paper-deep);
    border: 1.5px solid var(--rule);
  }
  .panel-accent {
    background: #FFFFFF;
    border: 2px solid var(--accent);
    box-shadow: 0 14px 36px rgba(20, 24, 32, 0.07);
  }
  .panel-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 15px;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 12px;
  }
  .panel-muted .panel-tag { color: var(--muted); }
  .panel-accent .panel-tag { color: var(--accent); }
  .takeaway {
    margin-top: 24px;
    padding: 18px 26px;
    border-radius: 14px;
    background: #11151E;
    color: #F8F7F4;
    font-size: 22px;
    font-weight: 500;
  }
  .takeaway strong { color: #FF8C66; }

  /* Q4 2026 Update Badge & Callout */
  .update-badge {
    position: absolute;
    top: 30px;
    right: 76px;
    background: var(--accent);
    color: #FFFFFF;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 6px 14px;
    border-radius: 999px;
    box-shadow: 0 6px 16px rgba(20, 24, 32, 0.14);
  }
  .update-box {
    margin-top: 16px;
    padding: 14px 20px;
    border-radius: 12px;
    background: var(--accent-soft);
    border: 1.5px solid var(--accent);
    color: var(--ink);
    font-size: 19px;
    line-height: 1.42;
  }
  .update-box strong {
    color: var(--accent);
  }
  .update-box code {
    background: #FFFFFF;
    font-size: 0.85em;
  }

  .diagram-wrap {
    margin-top: 14px;
    background: #FFFFFF;
    border: 1.5px solid var(--rule);
    border-radius: 18px;
    padding: 18px 24px;
    box-shadow: 0 10px 28px rgba(20, 24, 32, 0.05);
  }
---

<!-- _class: lead -->

# AI Native Dev
## Week 4
### Adrián Catalán · @adriancs.tech · Universidad Galileo

---

<div class="update-badge">UPDATE</div>

# The Application

"TraderPulse" is a **Financial SaaS Dashboard** that combines real-time market data with AI-driven sentiment analysis.

*   **Stack**: Next.js 16 (Global Frontend), FastAPI (Python Backend).
*   **Data**: Live stock quotes via Yahoo Finance (`yfinance`).
*   **AI**: Gemini 3.8 Flash for "Bullish/Bearish" sentiment detection.
*   **Architecture**: Decoupled Monorepo (Frontend + Backend).

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Actualizado a <code>gemini-3.8-flash</code> con esquema Pydantic (<code>SentimentAnalysis</code>), fallback sin API key y contenedores frontend en <strong>Node 22</strong>.</div>

---

# TraderPulse · Live Dashboard

<div style="display:flex;justify-content:center;margin-top:10px;"><img src="../traderpulse/assets/slide-dashboard.png" style="max-height:470px;width:auto;object-fit:contain;" /></div>

---

<!-- _class: lead -->

# Topic 1: Decoupled Architecture

---

# Why Separate Frontend & Backend?

**The "Monolith" vs "Decoupled"**

*   **Frontend (Next.js)**: Needs "Edge" speed, SEO, and fast iteration. Best on **Vercel**.
*   **Backend (FastAPI)**: Needs raw compute, heavy libraries (Pandas, yfinance), and long-running threads. Best on **Cloud Run**.

**The AI Advantage**:
*   AI Agents thrive on "Separation of Concerns".
*   You can assign one Agent to the "API Contract" and another to the "UI Implementation".

---

<div class="update-badge">UPDATE</div>

# Decoupled Architecture: High Level

Separate concerns, separate scaling, typed REST contract.

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 245" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs><marker id="a4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#4338CA"/></marker></defs>
  <rect x="20" y="65" width="180" height="96" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="110" y="110" text-anchor="middle" font-size="20" font-weight="700" fill="#141820">Browser</text>
  <text x="110" y="136" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#6B7280">HTTPS</text>
  <line x1="200" y1="113" x2="256" y2="113" stroke="#4338CA" stroke-width="3" marker-end="url(#a4)"/>

  <rect x="264" y="55" width="235" height="116" rx="14" fill="#EEF2FF" stroke="#4338CA" stroke-width="2"/>
  <text x="381" y="104" text-anchor="middle" font-size="20" font-weight="700" fill="#312E81">Next.js 16</text>
  <text x="381" y="134" text-anchor="middle" font-size="15" font-family="JetBrains Mono, monospace" fill="#4338CA">Vercel Edge · Node 22</text>
  <line x1="499" y1="113" x2="555" y2="113" stroke="#4338CA" stroke-width="3" marker-end="url(#a4)"/>

  <rect x="563" y="55" width="225" height="116" rx="14" fill="#141820"/>
  <text x="675" y="104" text-anchor="middle" font-size="20" font-weight="700" fill="#F8F7F4">FastAPI BFF</text>
  <text x="675" y="134" text-anchor="middle" font-size="15" font-family="JetBrains Mono, monospace" fill="#A5B4FC">Cloud Run · Python</text>
  <line x1="788" y1="90" x2="846" y2="70" stroke="#4338CA" stroke-width="2.5" marker-end="url(#a4)"/>
  <line x1="788" y1="136" x2="846" y2="156" stroke="#4338CA" stroke-width="2.5" marker-end="url(#a4)"/>

  <rect x="854" y="34" width="168" height="66" rx="12" fill="#FFFFFF" stroke="#D4D0C7" stroke-width="1.5"/>
  <text x="938" y="73" text-anchor="middle" font-size="17" font-weight="700" fill="#141820">yfinance</text>
  <rect x="854" y="124" width="168" height="66" rx="12" fill="#FFFFFF" stroke="#4338CA" stroke-width="1.5"/>
  <text x="938" y="163" text-anchor="middle" font-size="16" font-weight="700" fill="#4338CA">Gemini 3.8 Flash</text>
</svg>
</div>

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> El diagrama ahora muestra <code>gemini-3.8-flash</code> y Node 22. El frontend de TraderPulse hace <strong>dos llamadas</strong> al backend: <code>/api/v1/stocks/{symbol}</code> (precio e histórico) y <code>/api/v1/sentiment/{symbol}</code> (análisis de Gemini).</div>

---

# The "Contract First" Approach

How do we keep them in sync? **OpenAPI (Swagger)**.

1.  **Backend Agent**: "Create a FastAPI endpoint `GET /sentiment` returning `{ sentiment: string }`."
2.  **Frontend Agent**: "Read the `openapi.json` from the backend and generate a typed TypeScript client."

*Result: Type-safe integration without the monolith headache.*

---

# Design Pattern: Backend for Frontend (BFF)

In **TraderPulse**, our FastAPI Service is not just a data API, it's a **BFF**.

*   **Aggregator**: It calls Yahoo Finance (Source A) + Gemini AI (Source B).
*   **Transformer**: `/api/v1/sentiment/{symbol}` fetches the quote from Yahoo Finance, gives it to Gemini as context, and returns a simple `{ sentiment, justification }`.
*   **Simplifier**: The Frontend makes **two calls** to our API (`/stocks/{symbol}` for price and history, `/sentiment/{symbol}` for the AI view). It never talks to Yahoo Finance or Gemini directly.

---

# Backend Architecture

**Modern Python for AI (FastAPI + Python 3.12+)**

*Project: **front-back-boilerplate** (TraderPulse reads `CORS_ORIGINS` and `GEMINI_API_KEY` with defaults instead).*

1.  **Validation First**: `Pydantic Settings` (v2+) reads `.env` and crashes early if `FRONTEND_URL` is missing. Copy `.env.example` to `.env` first.
2.  **Security**: Strict CORS Middleware. Only the specific Vercel URL is allowed to talk to us.
3.  **Performance**: Python 3.12+ has significant speed improvements over older versions.

---

# Prompt: Backend Specification

*Project: **front-back-boilerplate** (`prompts/front-back-boilerplate.md`), not TraderPulse.*

We explicitly ask for these standards to avoid "Hello World" quality code.

> "Create a **FastAPI** backend using **Python 3.12+**.
> * **Environment Validation**: Use **Pydantic Settings** to validate `FRONTEND_URL`.
> * **CORS**: Middleware that strictly allows `FRONTEND_URL`.
> * **DevOps**: `Dockerfile` using `python:3.12-slim` multi-stage build."

---

# Frontend Architecture (Next.js 16)

**Safety at the Edge**

*Project: **front-back-boilerplate**. TraderPulse's frontend does not use Zod.*

1.  **Runtime Validation**: `Zod` checks environment variables at build time. No more `undefined` API calls.
2.  **Server Components**: Fetch data on the server (close to the DB/API), send HTML to the user.
3.  **Client Components**: Handle the interactive bits (Buttons, Optimistic Updates).

---

# Prompt: Frontend Specification

Directing the Agent on Architecture.

*Project: **front-back-boilerplate**: the `/health` endpoint and Zod live there, not in TraderPulse.*

> "**Data Consumption**:
> * Implement a **Server Component** to fetch the `/health` status.
> * Implement a **Client Component** using `shadcn/ui` to display status.
> * **Environment**: Use **Zod** to validate `NEXT_PUBLIC_API_URL`."

---

# Key Takeaway: Decoupled Architecture

Separate stacks allow separate velocities.

*   **Teams**: One team can deploy the Frontend (Vercel) 10 times a day, while the Backend team (Cloud Run) ships weekly stable releases.
*   **Scale**: The Frontend scales on the Edge (globally). The Backend scales on Compute (regionally).
*   **Complexity**: Higher initial setup (CORS, JWT, Git Ops), but infinite scalability.

---

<!-- _class: lead -->

# Topic 2: Deployment

---

# The AI Deployment Paradox

**Traditional DevOps**:
Write Code -> Push -> CI/CD -> Build -> Deploy.
*   *Bottleneck*: Configuration (YAML hell, Secret management).

**AI-Native DevOps**:
Prompt -> Config Generation -> Deploy.
*   *Advantage*: Agents understand the *infrastructure* code (Terraform, Dockerfiles) better than most devs.

---

# Prompt: Dockerizing Python

We need to containerize the FastAPI backend for Cloud Run.

> **Prompt**: "Create an optimized `Dockerfile` for a FastAPI application using Python 3.12-slim.
> 1. Use multi-stage builds to minimize image size.
> 2. Install production dependencies (gunicorn/uvicorn).
> 3. Ensure the container runs as a non-root user for security.
> 4. Expose port 8080."

---

<div class="update-badge">UPDATE</div>

<style scoped>
pre { font-size: 15px; line-height: 1.35; padding: 12px 20px; margin: 4px 0 8px; }
pre code { font-size: 15px; line-height: 1.35; }
</style>

# Example: The Real Dockerfile

```dockerfile
# Etapa 1: instala las dependencias en un prefijo aparte
FROM python:3.12-slim AS builder
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# Etapa 2: imagen final, sin compilador y sin root
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY . backend/
RUN useradd -m appuser && chown -R appuser /app
USER appuser
# Cloud Run usa el puerto 8080
EXPOSE 8080
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

<div class="update-box" style="margin-top:8px;padding:10px 18px;font-size:17px;"><strong>UPDATE · Q4 2026:</strong> Este es el archivo real <code>traderpulse/backend/Dockerfile</code>. Ahora es <strong>multi-stage</strong>, corre como <strong>usuario sin privilegios</strong> y arranca <code>backend.main:app</code>. Antes tenía una sola etapa, corría como root y usaba <code>main:app</code>.</div>

---

# Cloud Architecture: Serverless

Scale-to-zero containers with managed secrets and zero server maintenance.

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 245" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs><marker id="a4b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#4338CA"/></marker></defs>
  <rect x="28" y="64" width="180" height="96" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="118" y="118" text-anchor="middle" font-size="20" font-weight="700" fill="#141820">User</text>
  <line x1="208" y1="112" x2="268" y2="112" stroke="#4338CA" stroke-width="3" marker-end="url(#a4b)"/>

  <rect x="276" y="54" width="230" height="116" rx="14" fill="#FFFFFF" stroke="#141820" stroke-width="2"/>
  <text x="391" y="102" text-anchor="middle" font-size="21" font-weight="700" fill="#141820">Vercel</text>
  <text x="391" y="132" text-anchor="middle" font-size="15" font-family="JetBrains Mono, monospace" fill="#6B7280">Next.js Frontend</text>
  <line x1="506" y1="112" x2="566" y2="112" stroke="#4338CA" stroke-width="3" marker-end="url(#a4b)"/>

  <rect x="574" y="54" width="230" height="116" rx="14" fill="#141820"/>
  <text x="689" y="102" text-anchor="middle" font-size="21" font-weight="700" fill="#F8F7F4">Cloud Run</text>
  <text x="689" y="132" text-anchor="middle" font-size="15" font-family="JetBrains Mono, monospace" fill="#A5B4FC">Scale-to-zero API</text>
  <line x1="804" y1="112" x2="854" y2="112" stroke="#4338CA" stroke-width="2.5" stroke-dasharray="6 4" marker-end="url(#a4b)"/>

  <rect x="862" y="64" width="154" height="96" rx="14" fill="#EEF2FF" stroke="#4338CA" stroke-width="2"/>
  <text x="939" y="106" text-anchor="middle" font-size="17" font-weight="700" fill="#312E81">Secret</text>
  <text x="939" y="132" text-anchor="middle" font-size="17" font-weight="700" fill="#312E81">Manager</text>
</svg>
</div>

---

# Prompt-Driven Operations

Instead of clicking buttons in the console, we prompt the deployment steps.

> **Prompt**: "Deploy the **TraderPulse** SaaS to production...
> 1. **Secret Creation:** Create one secret in GSM: `traderpulse-gemini-key`.
> 2. **Cloud Run Deploy:** Service name `traderpulse-api`, map GSM secret to env var `GEMINI_API_KEY`.
> 3. **Frontend:** Deploy to Vercel and set `NEXT_PUBLIC_API_URL`."

*Note: This isn't strict "IaC" (Terraform), but "Ops via Instruction".*

---

# Security: Managing Secrets

**Never** hardcode API keys.

1.  **Local**: `.env` file (GitIgnored).
2.  **Production**: Google Secret Manager / Vercel Environment Variables.

**The Prompt connection**:
> "**Security:** Google Secret Manager (GSM) for `GEMINI_API_KEY`. ensuring the Cloud Run Service Account has the 'Secret Manager Secret Accessor' role."

---

# Git Ops: The Vercel Flow

Automation begins at `git push`.

1.  **Connect**: Link GitHub Repo to Vercel Project.
2.  **Trigger**: Push to `main` -> Vercel Start Build.
3.  **Preview**: Push to `feature-branch` -> Vercel creates a **Preview URL** (e.g., `app-git-feat.vercel.app`).

*Value*: Zero-touch deployment for the Frontend.

---

# Vercel CLI: The Manual Alternative

Sometimes you want to test a deploy *without* a git commit.

**The Command**:
`vercel` (Preview) | `vercel --prod` (Production)

*   **UseCase**: Quick iterations, debugging build errors locally, or deploying from a local folder without syncing to GitHub.
*   **Mechanism**: Uploads the `.next` build (or source) directly to the Vercel Edge Network.

---

<div class="update-badge">UPDATE</div>

# CI/CD: Reliability Pipeline

Before we deploy, we verify automatically on every push.

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 230" width="100%" height="215" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs><marker id="a4c" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#4338CA"/></marker></defs>
  <rect x="24" y="62" width="190" height="96" rx="14" fill="#F8F7F4" stroke="#D4D0C7" stroke-width="2"/>
  <text x="119" y="106" text-anchor="middle" font-size="20" font-weight="700" fill="#141820">Git Push</text>
  <text x="119" y="132" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#6B7280">Trigger CI</text>
  <line x1="214" y1="110" x2="264" y2="110" stroke="#4338CA" stroke-width="3" marker-end="url(#a4c)"/>

  <rect x="272" y="62" width="215" height="96" rx="14" fill="#EEF2FF" stroke="#4338CA" stroke-width="2"/>
  <text x="379" y="106" text-anchor="middle" font-size="20" font-weight="700" fill="#312E81">Run Tests</text>
  <text x="379" y="132" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#4338CA">pytest + Vitest</text>
  <line x1="487" y1="110" x2="537" y2="110" stroke="#4338CA" stroke-width="3" marker-end="url(#a4c)"/>

  <rect x="545" y="62" width="215" height="96" rx="14" fill="#141820"/>
  <text x="652" y="106" text-anchor="middle" font-size="20" font-weight="700" fill="#F8F7F4">Build Image</text>
  <text x="652" y="132" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#A5B4FC">Docker + Next</text>
  <line x1="760" y1="110" x2="810" y2="110" stroke="#4338CA" stroke-width="3" marker-end="url(#a4c)"/>

  <rect x="818" y="62" width="198" height="96" rx="14" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>
  <text x="917" y="106" text-anchor="middle" font-size="20" font-weight="700" fill="#065F46">Deploy</text>
  <text x="917" y="132" text-anchor="middle" font-size="14" font-family="JetBrains Mono, monospace" fill="#059669">Cloud Run + Vercel</text>
</svg>
</div>

<div class="update-box" style="padding:10px 18px;font-size:17px;"><strong>UPDATE · Q4 2026:</strong> TraderPulse trae <code>traderpulse/.github/workflows/ci.yml</code>: lint, pruebas y build del frontend, y <code>pytest backend</code>. No construye la imagen ni despliega: eso lo hacen Vercel (Git Ops) y <code>gcloud run deploy</code>. GitHub solo lo ejecuta si <code>.github/</code> está en la raíz de tu repositorio.</div>

---

# Key Takeaway: Deployment

AI turns DevOps from "specialized knowledge" into "standard workflow".

*   **Rule**: Let the AI write the Dockerfile and YAML. You review the Security.
*   **Shift**: From "Configuring Servers" to "Defining Architecture".

---

<!-- _class: lead -->

# Topic 3: Future of Software Engineering

---

# The Shift: Coder to Architect

**Yesterday**:
*   Value = Syntax knowledge + Typing speed.
*   Task = "Write a function to sort this list."

**Tomorrow (AI-Native)**:
*   Value = System Design + Problem Solving + Review.
*   Task = "Design a resilient payment processing system that handles 10k RPS."

---

# The "On-Call" Developer

Coding is becoming simpler, but **Systems** are becoming more complex.

*   You are no longer the *Manual Laborer* laying bricks.
*   You are the *Site Foreman* directing a team of robot workers (Agents).
*   **Responsibility**: When the robot builds a wall in the wrong place, **YOU** are responsible.

---

# Code is Ephemeral

We used to treat code like a **Pet** (naming it, grooming it, loving it).
Now, code is **Cattle**.

*   **Then**: Refactoring a legacy class took weeks.
*   **Now**: "Rewrite this service in Rust" takes minutes.
*   **Implication**: Don't get attached to implementation details. Get attached to **Interfaces** and **Business Logic**.

---

<div class="update-badge">UPDATE</div>

# The Rise of "Agentic Dev"

*   **Definition**: Building software by describing the *experience* and *outcome* relying on autonomous agents for implementation.
*   **Tools**: Claude Code, Codex and Antigravity SDK.
*   **Risk**: Building a beautiful house with no foundation.
*   **Mitigation**: The **AI-Native SDLC** (Week 2) – Structural integrity checks.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> La lista de herramientas ahora es <strong>Claude Code</strong>, <strong>Codex</strong> y <strong>Antigravity SDK</strong>.</div>

---

# Agentic Workflows at Scale

Parallel specialized agents synchronized by shared contracts and automated gates.

<div class="diagram-wrap" style="padding:16px 20px;">
<svg viewBox="0 0 1040 265" width="100%" height="250" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
  <defs><marker id="a4d" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="#4338CA"/></marker></defs>
  <rect x="400" y="10" width="240" height="54" rx="12" fill="#141820"/>
  <text x="520" y="43" text-anchor="middle" font-size="19" font-weight="700" fill="#F8F7F4">Architect / Lead</text>
  <line x1="460" y1="64" x2="260" y2="104" stroke="#4338CA" stroke-width="2.5" marker-end="url(#a4d)"/>
  <line x1="580" y1="64" x2="780" y2="104" stroke="#4338CA" stroke-width="2.5" marker-end="url(#a4d)"/>

  <rect x="140" y="108" width="240" height="60" rx="12" fill="#EEF2FF" stroke="#4338CA" stroke-width="2"/>
  <text x="260" y="144" text-anchor="middle" font-size="19" font-weight="700" fill="#312E81">Backend Agent</text>
  <rect x="660" y="108" width="240" height="60" rx="12" fill="#EEF2FF" stroke="#4338CA" stroke-width="2"/>
  <text x="780" y="144" text-anchor="middle" font-size="19" font-weight="700" fill="#312E81">Frontend Agent</text>

  <line x1="260" y1="168" x2="460" y2="202" stroke="#4338CA" stroke-width="2.5" marker-end="url(#a4d)"/>
  <line x1="780" y1="168" x2="580" y2="202" stroke="#4338CA" stroke-width="2.5" marker-end="url(#a4d)"/>

  <rect x="330" y="204" width="380" height="52" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>
  <text x="520" y="236" text-anchor="middle" font-size="18" font-weight="700" fill="#065F46">Automated QA + Human Merge Gate</text>
</svg>
</div>

---

# Code as Commodity

**Chris Messina's Hypothesis**:
With Generative AI, code is becoming as abundant and cheap as salt.

*   **The Shift**: The value isn't in *writing* the code anymore, but in **what** code you write and **why**.
*   **New Skills**: Judgment, Taste, Orchestration, and Narration.
*   **Reality**: "If you can describe it, you can build it." The barrier is no longer syntax, but **Imagination** and **Clarity**.

---

# The New Archetypes

As the "Coder" role fades, three new roles emerge:

1.  **The Mixologist**: Combines APIs and existing components to create novel solutions. Remixes ingredients to produce unique value.
2.  **The Producer**: Brings "Taste" and "Judgment". Orchestrates the AI signals to separate the noise. Focuses on the *Experience*.
3.  **The Architect**: Designs the *Environment* not just the function. Anticipates how users inhabit the system. Makes structure inevitable.

---

# Key Takeaway: Future

**The Evolution of Value**:
*   **From**: "How do I implement this loop?" (Syntax)
*   **To**: "How does this system fail?" (Architecture) & "Is this worth building?" (Product).

> "The specific language matters less. The fundamental understanding of Computing (Memory, Network, Latency) and the **Human Capacity for Creativity & Taste** matters more." - *Become the Architect of your own Tools.*

---

<!-- _class: lead -->

# Deep Dive

---

# The Cost of Intelligence

We are building apps that rely on expensive inference.

*   **Traditional App**: Query DB -> Return JSON. (Micro-cents).
*   **AI App**: Query DB -> **Inference (Gemini)** -> Return JSON. (Milli-cents).

**The "Token Tax"**:
Every feature you add that uses AI increases the **Marginal Cost** per user.
*   *Optimization*: Use smaller models (Gemini Flash) for specific tasks. Save "Pro" models for complex reasoning.

---

<div class="update-badge">UPDATE</div>

# Latency vs Accuracy

**Trade-off**:
*   **Frontier models (e.g., Gemini 4 Neon)**: Higher reasoning, slower responses.
*   **Gemini 3.8 Flash**: Lower reasoning, much faster responses.

**In TraderPulse**:
We use **Flash** because "Real-time" sentiment requires speed. We accept slightly less nuance for significantly faster updates.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Usa <strong>Gemini 3.8 Flash</strong> o <strong>Gemini 4 Hydrogen</strong> para inferencia rápida dentro de la app, y <strong>Gemini 4 Neon, Gemini 4 Argon, Gemini 4 Carbon, Claude Opus 5.5 o GPT-6.2 Sol</strong> en tu entorno de desarrollo para diseño, pruebas y ops. <strong>Gemini 3.8 Flash</strong> tiene niveles de <em>thinking</em> ajustables: el trade-off entre latencia y razonamiento se ajusta dentro del mismo modelo.</div>

---

<div class="update-badge">UPDATE</div>

# Code Spotlight: The "Typed AI" Pattern

Prevent the AI from breaking the frontend with **Pydantic `response_schema`**:

```python
class SentimentAnalysis(BaseModel):
    sentiment: Literal["Bullish", "Bearish", "Neutral"]
    justification: str

response = client.models.generate_content(
    model=settings.GEMINI_MODEL,  # default: "gemini-3.8-flash"
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=SentimentAnalysis,
    ),
)
```

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> Reemplazamos <code>gemini-2.0-flash</code> del video original por <code>gemini-3.8-flash</code> configurable vía <code>GEMINI_MODEL</code> y validación de esquema con Pydantic.</div>

---

# Architecture: Dynamic Context Injection

We don't just ask "What do you think of Apple?". We **inject** the live data first.

```python
async def analyze_sentiment(symbol: str, market_data: dict):
    prompt = f"""
    Analyze the following market data for {symbol}:
    {json.dumps(market_data)}  <-- REAL-TIME CONTEXT
    
    Output JSON: {{ "sentiment": "Bullish", "justification": "..." }}
    """
```

*   **Design Choice**: The Backend acts as the **Context Aggregator**. It fetches `yfinance` data (Cheap/Fast) and feeds it to Gemini (Smart), reducing hallucination risk.

---

<!-- _class: lead -->

# The Challenge
## Gamification & Engagement

---

# The Challenge: Gamification

**Context**: Users visit the dashboard but don't stay. We need to "hook" them.

**Starting point**: the repo already ships `GET /api/v1/gamification/status` (it returns **simulated** fixed data) and the `GamificationSidebar` component. The challenge is to make it **real**.

**Objective**: Implement a **Gamification System** into TraderPulse.
1.  **XP System**: Users gain "Analysis Points" for every stock they analyze.
2.  **Badges**: Award "Bull Market Expert" badge after 5 analyses.
3.  **UI**: Updates to the Sidebar to show Level/Points.

**Constraint**: Reference the `create-app.md` prompt requirements for the "Gamification Sidebar".

---

<div class="update-badge">UPDATE</div>

# Definition of Done

- [ ] **Backend**: `GET /api/v1/gamification/status` returns points computed from real analyses (not the fixed simulated values).
- [ ] **Badge**: "Bull Market Expert" unlocks after 5 analyses.
- [ ] **Frontend**: Sidebar displays "Level" and a Progress Bar.
- [ ] **State**: Analyzing a stock updates the points counter (Client-side optimistic update).
- [ ] **Notification**: Sonner Toast "XP Gained!" on analysis.
- [ ] **Deploy**: Successfully deployed to Vercel/Cloud Run.

<div class="update-box"><strong>UPDATE · Q4 2026:</strong> El endpoint y el sidebar ya existen: el reto es volverlos reales. Verifica <code>pytest backend</code> desde <code>traderpulse/</code> (4/4), y <code>npm run lint</code>, <code>npm test</code> y <code>npm run build</code> en <code>frontend/</code>. Guía completa en <a href="https://github.com/ykro/ai-native-dev/blob/main/2026/week4/GUIA-PRACTICA-TRADERPULSE.md">2026/week4/GUIA-PRACTICA-TRADERPULSE.md</a>.</div>

---

<!-- _class: lead -->

# Resources

---

# Resources: Deployment

*   **[Google Cloud Run Documentation](https://cloud.google.com/run/docs/quickstarts/deploy-container)** - The Serverless Container standard.
*   **[Twelve-Factor App](https://12factor.net/)** - The methodology for building SaaS apps (Config, Backing Services).
*   **[GitHub Actions for Python](https://docs.github.com/en/actions/automating-builds-and-tests/building-and-testing-python)** - CI/CD pipelines.
*   **[Vercel Deployment Guide](https://vercel.com/docs/deployments/overview)** - Next.js optimized hosting.

---

# Resources: The Future

*   **[The End of Programming (Matt Welsh)](https://cacm.acm.org/opinion/the-end-of-programming/)** - Controversial but essential reading.
*   **[Code as Commodity (Chris Messina)](https://medium.com/chris-messina/code-as-commodity-b9b7492dc4eb)** - The rise of the Mixologist, Producer, and Architect.
*   **[Jevons Paradox in AI](https://en.wikipedia.org/wiki/Jevons_paradox)** - Why AI won't reduce the demand for code, but explode it.
*   **[Software 2.0 (Andrej Karpathy)](https://karpathy.medium.com/software-2-0-a64152b37c35)** - The shift from explicit code to learned weights.
