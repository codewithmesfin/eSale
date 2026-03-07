from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from app.core.config import get_settings

settings = get_settings()

async_engine = create_async_engine(
    settings.database_url, future=True, pool_pre_ping=True
)

AsyncSessionLocal = sessionmaker(
    bind=async_engine, class_=AsyncSession, expire_on_commit=False, autoflush=False, autocommit=False
)

# Synchronous engine for Celery tasks
sync_engine = create_engine(settings.sync_database_url, future=True, pool_pre_ping=True)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
