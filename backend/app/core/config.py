from functools import lru_cache
from pydantic import BaseModel
import os

class Settings(BaseModel):
    app_name: str = os.getenv("APP_NAME", "eSales API")
    env: str = os.getenv("ENV", "development")
    secret_key: str = os.getenv("SECRET_KEY", "change-me")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
    refresh_token_expire_minutes: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_MINUTES", str(60*24*7)))  # default 7 days

    database_url: str = os.getenv("DATABASE_URL", "postgresql+asyncpg://esales:esales@localhost:5432/esales")
    sync_database_url: str = os.getenv("SYNC_DATABASE_URL", "postgresql+psycopg2://esales:esales@localhost:5432/esales")

    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    celery_broker_url: str = os.getenv("CELERY_BROKER_URL", os.getenv("REDIS_URL", "redis://localhost:6379/0"))
    celery_result_backend: str = os.getenv("CELERY_RESULT_BACKEND", os.getenv("REDIS_URL", "redis://localhost:6379/0"))

    superadmin_email: str = os.getenv("SUPERADMIN_EMAIL", "admin@example.com")
    superadmin_password: str = os.getenv("SUPERADMIN_PASSWORD", "admin123")

@lru_cache()
def get_settings() -> Settings:
    return Settings()
