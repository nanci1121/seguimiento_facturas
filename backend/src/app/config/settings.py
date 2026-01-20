from pydantic_settings import BaseSettings
from functools import lru_cache
import os

class Settings(BaseSettings):
    APP_NAME: str = "FacturacionDashboard"
    APP_ENV: str = "local"
    DEBUG: bool = True
    SECRET_KEY: str = "secret"
    
    # DATABASE
    DATABASE_URL: str = "sqlite:///../facturas.db"
    
    # SECURITY
    JWT_SECRET: str = "jwt-secret"
    JWT_EXPIRE_MINUTES: int = 60
    ENCRYPTION_KEY: str = "encryption-key-32chars"
    
    # UPLOADS
    MAX_UPLOAD_SIZE: int = 10485760
    ALLOWED_EXTENSIONS: str = "pdf,xml,jpg,png"
    UPLOAD_DIR: str = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "uploads")

    class Config:
        env_file = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))), ".env")

@lru_cache()
def get_settings():
    return Settings()
