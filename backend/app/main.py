from fastapi import FastAPI
from fastapi.security import OAuth2PasswordBearer, HTTPBearer
from app.api.router import api_router
from app.core.logging import setup_logging, logger
from app.db.session import async_engine
from app.db.models import Base

setup_logging()

# OAuth2 scheme for Swagger UI
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")
http_bearer = HTTPBearer()

app = FastAPI(
    title="eSales API",
    description="eSales API with OAuth2 Bearer token authentication",
    version="1.0.0",
)


@app.on_event("startup")
async def on_startup():
    # Create all tables if they don't exist (for development only)
    # In production, use migrations (Alembic)
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("startup_initializing")


@app.get('/healthz')
async def healthz():
    return {"status": "ok"}


app.include_router(api_router, prefix="/api/v1")
