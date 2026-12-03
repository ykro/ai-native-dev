from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache
from pathlib import Path

class Settings(BaseSettings):
    APP_NAME: str = "TraderPulse API"
    VERSION: str = "1.0.0"

    # External APIs
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-3.8-flash"
    # Optional instead of GEMINI_API_KEY: Vertex AI with Application Default Credentials
    GOOGLE_GENAI_USE_VERTEXAI: bool = False
    GOOGLE_CLOUD_PROJECT: str = ""
    GOOGLE_CLOUD_LOCATION: str = "global"

    # CORS (comma separated list of origins)
    CORS_ORIGINS: str = "http://localhost:3000"

    model_config = SettingsConfigDict(env_file=Path(__file__).parent / ".env", extra="ignore")

@lru_cache
def get_settings():
    return Settings()
