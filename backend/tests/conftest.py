import os
import asyncio
import pytest
from httpx import AsyncClient, ASGITransport
from sqlalchemy import types
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.schema import CreateColumn
from sqlalchemy.ext.compiler import compiles

@compiles(types.UUID, 'sqlite')
def compile_uuid_sqlite(type_, compiler, **kw):
    return "CHAR(32)"

@compiles(types.JSON, 'sqlite')
def compile_json_sqlite(type_, compiler, **kw):
    return "TEXT"

@compiles(JSONB, 'sqlite')
def compile_jsonb_sqlite(type_, compiler, **kw):
    return "TEXT"

# Force SQLite for tests to avoid asyncpg loop issues
os.environ.setdefault('DATABASE_URL', 'sqlite+aiosqlite:///./test.db')
os.environ.setdefault('SYNC_DATABASE_URL', 'sqlite+pysqlite:///./test.db')

from app.main import app
from app.db.session import async_engine, AsyncSessionLocal
from app.db.models import Base
from app.cache.redis import redis_client

# Ensure a single event loop for the whole test session to avoid asyncpg loop mismatches
@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"

@pytest.fixture(scope="session", autouse=True)
async def setup_db():
    # Ensure tables exist before tests
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

@pytest.fixture(autouse=True)
async def clear_redis():
    # Clear Redis between tests to avoid cross-test leakage
    try:
        await redis_client.flushdb()
    except Exception:
        pass
    yield

@pytest.fixture()
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

@pytest.fixture()
async def db_session():
    async with AsyncSessionLocal() as session:
        yield session
