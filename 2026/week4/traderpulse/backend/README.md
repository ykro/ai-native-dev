# TraderPulse Backend

The **TraderPulse Backend** is a robust, async-first REST API built with [FastAPI](https://fastapi.tiangolo.com/). It serves as the intelligent core of the platform, aggregating real-time market data and generating AI-powered sentiment analysis.

## 🌟 Features

- **Real-Time Market Data**: Proxies data from Yahoo Finance (`yfinance`) to provide sub-second price updates without managing complex WebSocket connections.
- **AI Sentiment Engine**: A dedicated integration with **Google Gemini 3.8 Flash** (`gemini-3.8-flash`, configurable with `GEMINI_MODEL`) that analyzes market context to generate "Bullish", "Bearish", or "Neutral" signals with natural language justifications.
- **Resilient Architecture**: Built with Pydantic for strict data validation and robustness against external API failures.
- **CORS Enabled**: Configured to securely communicate with the Next.js frontend.

## 🔌 API Reference

### Market Data (`/api/v1/stocks`)

- **GET** `/stocks/{symbol}`
    - **Description**: Returns the real-time quote and one month of daily closes for a given symbol (e.g., `AAPL`, `BTC-USD`). Returns 404 if the symbol is not found.
    - **Response** (`price`, `change_percent` and `volume` are strings; `close` is a number):
        ```json
        {
          "realtime": {
            "symbol": "AAPL",
            "price": "150.25",
            "change_percent": "0.8300%",
            "volume": "50000000"
          },
          "historical": [
            { "date": "2026-11-03", "close": 149.0 },
            { "date": "2026-11-04", "close": 150.25 }
          ]
        }
        ```

### AI Sentiment (`/api/v1/sentiment`)

- **GET** `/sentiment/{symbol}`
    - **Description**: Triggers a live inference call to Gemini 3.8 Flash. It feeds the current quote to the model and requests a sentiment assessment in Spanish. Without `GEMINI_API_KEY`, or if the call fails, it returns a `Neutral` demo response.
    - **Response**:
        ```json
        {
          "sentiment": "Bullish",
          "justification": "Strong upward momentum observed in the last trading session..."
        }
        ```
    - `sentiment` is one of `Bullish`, `Bearish` or `Neutral`. The API does not return `symbol` or a confidence score.

### Gamification (`/api/v1/gamification`)

- **GET** `/gamification/status`
    - **Description**: Returns **simulated** data for the sidebar (fixed values, not tied to the user's activity). Making it real is the week 4 challenge.
    - **Response**:
        ```json
        {
          "investor_level": "Intermedio",
          "analysis_points": 1250,
          "badges": ["Primer Análisis", "Toro de Oro", "Visualizador"],
          "next_level_progress": 75
        }
        ```

## 🛠️ Data Models

The application uses Pydantic models for all data exchange. Key models include:

- **`SentimentAnalysis`** (`services/ai_service.py`): The structured output from the AI model (`sentiment` and `justification`).

The stock endpoints return plain dictionaries built in `services/market_service.py`.

## 🚀 Deployment (Google Cloud Run)

The backend is designed to run serverless on Cloud Run.

### Prerequisites
- Google Cloud Project
- Service Account with `Secret Manager Secret Accessor` role.

### Steps
1.  **Secrets**: Create `traderpulse-gemini-key` in Google Secret Manager.
2.  **Deploy** (from `backend/`; the Dockerfile builds the image):
    ```bash
    gcloud run deploy traderpulse-api \
      --source . \
      --region us-central1 \
      --allow-unauthenticated \
      --set-secrets="GEMINI_API_KEY=traderpulse-gemini-key:latest"
    ```

For setup and running instructions, please see the **[Onboarding Guide](./ONBOARDING.md)**.
