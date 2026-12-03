# Decoupled Boilerplate: Next.js 16 + FastAPI (Python 3.14)

A production-grade boilerplate demonstrating a strictly decoupled architecture with a modern frontend and high-performance backend.

## Architecture

The system follows a decoupled "Backend for Frontend" (BFF) style where the Next.js frontend consumes the FastAPI backend.

```mermaid
graph TD
    User[User / Browser] -->|HTTPS| Frontend[Next.js 16 Frontend]
    Frontend -->|HTTP / JSON| Backend[FastAPI Backend]
    
    subgraph "Frontend Context (Node.js)"
        UI[shadcn/ui Components]
        Zod[Zod Validation]
    end
    
    subgraph "Backend Context (Python 3.14)"
        API[FastAPI Endpoints]
        Pydantic[Pydantic Settings]
    end

    Frontend -- Strict CORS --> Backend
```

## Quick Start

For detailed setup instructions, please refer to [ONBOARDING.md](ONBOARDING.md).
For architecture decisions and patterns, see [TECHNICAL_DOCS.md](TECHNICAL_DOCS.md).

> [!NOTE]
> The repository includes `frontend/.env.local` and `backend/.env.example`. Copy the example to `backend/.env` before you run the backend or its tests (the Quick Start below does it). Without that file, `pytest` and `uvicorn` fail with `FRONTEND_URL Field required`. Both files contain **only** configuration URLs, not secrets.

### Backend (Python 3.14)

Navigate to `/backend`:

```bash
cd backend
# Create the config file (the repo only ships .env.example)
cp .env.example .env

# Create virtual environment (Python 3.12+ works)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -e ".[test]"

# Run Development Server
uvicorn main:app --reload --port 8000
```

### Frontend (Next.js 16)

Navigate to `/frontend`:

```bash
cd frontend
# Install dependencies
npm install

# Run Development Server
npm run dev
```

Visit `http://localhost:3000` to see the dashboard.

## Testing

- **Backend:** `pytest` (in `/backend`)
- **Frontend:** `npm test` (in `/frontend`)
