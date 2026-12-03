from typing import Literal
from google import genai
from google.genai import types
from pydantic import BaseModel
from ..config import get_settings
import json

settings = get_settings()

if settings.GEMINI_API_KEY:
    client = genai.Client(api_key=settings.GEMINI_API_KEY)
elif settings.GOOGLE_GENAI_USE_VERTEXAI:
    client = genai.Client(
        vertexai=True,
        project=settings.GOOGLE_CLOUD_PROJECT or None,
        location=settings.GOOGLE_CLOUD_LOCATION,
    )
else:
    client = None


class SentimentAnalysis(BaseModel):
    sentiment: Literal["Bullish", "Bearish", "Neutral"]
    justification: str


async def analyze_sentiment(symbol: str, market_data: dict):
    """
    Uses Gemini (default: gemini-3.8-flash) to analyze market data and return
    structured sentiment in Spanish.
    """
    if client is None:
        return {
            "sentiment": "Neutral",
            "justification": "Modo demo sin GEMINI_API_KEY configurada. Datos simulados.",
        }

    prompt = f"""
    Act as a financial analyst. Analyze the following market data for {symbol}:
    {json.dumps(market_data)}

    Provide a sentiment analysis in Spanish (max 2 sentences for justification).
    """

    try:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=SentimentAnalysis,
            ),
        )

        result = json.loads(response.text)
        return result
    except Exception as e:
        # Mock response on failure
        print(f"Gemini API Error: {e}")
        return {
            "sentiment": "Neutral",
            "justification": "No se pudo obtener el análisis en este momento. Datos simulados.",
        }
