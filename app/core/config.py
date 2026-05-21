from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # Uygulama
    APP_NAME: str = "Velox AI"
    DEBUG: bool = True
    SECRET_KEY: str = "autogrowth-secret-key-degistir"
    
    # Veritabanı
    DATABASE_URL: str = "sqlite:///./autogrowth.db"
    
    # OpenAI
    OPENAI_API_KEY: Optional[str] = None
    
    # Stripe
    STRIPE_SECRET_KEY: Optional[str] = None
    STRIPE_WEBHOOK_SECRET: Optional[str] = None
    
    # Meta
    META_APP_ID: Optional[str] = None
    META_APP_SECRET: Optional[str] = None
    GEMINI_API_KEY: Optional[str] = None

    class Config:
        env_file = ".env"

settings = Settings()