from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import Base, engine
from app.models import user
from app.api import auth
from app.api import campaigns
from app.api import settings as settings_router

# Veritabanı tablolarını oluştur
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    description="Otonom AI Pazarlama Platformu",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Router'ları ekle
app.include_router(auth.router)
app.include_router(campaigns.router)
app.include_router(settings_router.router)

@app.get("/")
def root():
    return {"message": "AutoGrowth AI çalışıyor 🚀", "status": "ok"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}